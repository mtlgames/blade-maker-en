"""Build the disc and check that it holds every write it should, nothing else, and no Japanese.

python -X utf8 tools/disc_check.py

The built image and the dump (checked against rom.sha1) are both unpacked into private folders; work/disc is not
trusted, and is itself compared with the dump's files. What the disc should hold is planned from script/:
- every file but BM.BIN and the EXE is identical
- the EXE: the original with the planned writes (the hooks and their bytes below, the font, one slot per string),
  each on the original bytes it expects, none overlapping another; no branch or jump lands inside a hook
- every code overlay likewise: string slots and tools/labels.py's patches, listed again below
- every script: the original's instructions, each Japanese string replaced by its English, choice windows grown
  to fit, jumps on the same instructions, byte for byte
- images are tools/gfx.py's; every preload bundle holds the files as they are now; everything else is identical
- no Japanese is left in the program files or the scripts but the runs listed in docs/jp_left.tsv, none of which
  anything points at; nothing points at the blanked category list
- docs/polish.md has no open line

A new kind of write must be added here, or this fails.
"""
import bisect
import copy
import hashlib
import shutil
import struct
import sys
import tempfile
from collections import Counter
from pathlib import Path

import bmarc
import bmlz
import build
import check_rom
import extract
import gfx
import insert
import labels
import letters
import romdiff
import spaced
import units
import vm

ROOT = build.ROOT
EXE = 'SLPS_017.95'
HEADER = 0x800  # of the PS-X EXE
RETAINED = ROOT / 'docs/jp_left.tsv'
COUNTS = {'exe': 178, 'overlay': 8, 'scripts': 19545}  # strings of the game

# What tools/asm/letters.asm writes: the two hooks, each two instructions for `j routine; nop` ...
HOOKS = {0x8001D4E4: ('e8ffbd27c07e8224', '80e7010800000000'),  # glyph lookup
         0x8001A750: ('0e00422421186200', 'a6e7010800000000')}  # dialogue advance
# ... the routines (the SHA-1 of the whole area they are assembled into) and the font
ROUTINES, ROUTINES_SIZE, ROUTINES_SHA1 = 0x80079E00, 0x1E0, 'd4e9b98f13f4c293f453c93b92df7d35352cede0'
FONT = 0x8007A000

# What tools/labels.py writes into the menu overlay 19998, written out a second time
MENU = 19998
CATEGORY_LIST = 0x800C4684  # the Japanese list: blanked, the list now lives in the replaced copy loop
LABEL_TABLES = {  # address: (original, new) u16 x 8
    0x800C44C8: ((0, 48, 96, 144, 0, 64, 96, 80), (0, 32, 128, 160, 0, 64, 112, 80)),
    0x800C44E8: ((48, 48, 48, 48, 64, 32, 96, 48), (32, 32, 32, 32, 64, 48, 80, 48)),
    0x800C4710: ((0, 48, 96, 144, 0, 64, 96, 176), (0, 32, 128, 160, 0, 64, 112, 176)),
}
LABEL_CODE = {  # address: (original, new) instruction
    0x800C6A18: (0x00C03821, 0x24070030), 0x800C6A24: (0x24020060, 0x24020050),
    0x800CA29C: (0x00C03821, 0x24070030), 0x800CA2A8: (0x24020060, 0x24020050),
    0x800CA2B0: (0x2402001C, 0x2402000E),
    0x800C8200: (0x27B30028, 0), 0x800C8208: (0x27B20064, 0),  # the list's start and end are set by the loop below
}
COPY_LOOP, LIST_HOME, AFTER_LOOP = 0x800C8108, 0x800C8120, 0x800C81D4
# The place names of the two maps (overlay 19995): cells shown of each, two letters a cell, originally and now
MAP = 19995
PLACE_WIDTHS = {  # address: (original, new) u16 per place, the names as they are on the disc
    0x800C45AC: ((2, 3, 2, 1, 3, 3), (3, 6, 3, 3, 6, 3)),
    0x800C462C: ((5, 3, 6, 4, 4, 6, 7, 7, 4, 5, 7, 5, 6, 3, 1), (6, 2, 7, 3, 3, 7, 7, 6, 3, 7, 6, 4, 6, 6, 5)),
}
PLACE_CODE = {  # the town's first place, 5 cells of 16 pixels in the middle: address: (original, new) instruction
    0x800C9768: (0x00A32823, 0), 0x800C9770: (0x24A500C6, 0x24A500CE), 0x800C9778: (0x2407000E, 0x24070010),
    # the window on the way out of a room, 80 -> 96 pixels wide
    0x800CB244: (0x24060050, 0x24060060), 0x800CB268: (0x24060050, 0x24060060),
    0x800CB2CC: (0x24060050, 0x24060060), 0x800CB2F0: (0x24060050, 0x24060060),
}


def exe_offset(address):
    return address - extract.EXE_BASE + HEADER


def branch_targets(code, base):
    """(address, target) of every word of code that reads as a MIPS branch or jump."""
    for i, (word,) in enumerate(struct.iter_unpack('<I', code[:len(code) // 4 * 4])):
        pc, op = base + 4 * i, word >> 26
        if op in (2, 3):
            yield pc, pc & 0xF0000000 | (word & 0x3FFFFFF) << 2
        elif op in (1, 4, 5, 6, 7):
            yield pc, pc + 4 + 4 * ((word & 0xFFFF) - ((word & 0x8000) << 1))


def references(code, base):
    """(address, value) of everything in code that may point somewhere: each word, and each lui with a later
    addiu, ori or load on its register."""
    words = [w for w, in struct.iter_unpack('<I', code[:len(code) // 4 * 4])]
    for i, word in enumerate(words):
        yield base + 4 * i, word
        if word >> 26 != 0x0F:
            continue
        register, high = word >> 16 & 31, (word & 0xFFFF) << 16
        for j in range(i + 1, min(i + 12, len(words))):
            use = words[j]
            op, low = use >> 26, use & 0xFFFF
            if op in (0x09, 0x0D, 0x20, 0x21, 0x23, 0x24, 0x25) and use >> 21 & 31 == register:
                yield base + 4 * j, high + low if op == 0x0D else (high + low - ((low & 0x8000) << 1)) & 0xFFFFFFFF


def game_strings(files, exe, records, parsed):
    """Problems unless records list every string of the original, with its Japanese and its slot."""
    def key(r):
        return r['id'], r['jp'], r.get('max'), r.get('table')

    want = Counter(key(r) for table in extract.extract(files, exe, parsed).values() for r in table)
    have = Counter(map(key, records))
    problems = [f'script/: {k[0]} is missing or differs from the game' for k in want - have]
    problems += [f'script/: {k[0]} is not a string of the game' for k in have - want]
    counts = Counter('exe' if r['id'].startswith('exe:') else 'overlay' if 'max' in r else 'scripts' for r in records)
    if counts != COUNTS:
        problems.append(f'script/: {dict(counts)} strings, expected {COUNTS}')
    return problems


def plan(files, exe, records):
    """(problems, plan) from the original's files. plan: 'exe' and each overlay id: [(offset, original bytes, new
    bytes, name)]; 'scripts': {file: (table, items with their windows grown, {offset: English})}."""
    parsed = extract.scripts(files)
    fields = insert.fields(parsed)
    english = units.expand(records, lambda r: insert.group(r, *fields))
    problems = game_strings(files, exe, records, parsed)
    writes = {'exe': [], **{fid: [] for fid in extract.OVERLAYS}}
    edits = {fid: {} for fid in parsed}

    def write(where, at, old, new, name):
        writes[where].append((at, old, new, name))

    body = exe[HEADER:]
    for address, (old, new) in HOOKS.items():
        write('exe', exe_offset(address), bytes.fromhex(old), bytes.fromhex(new), f'hook at {address:08x}')
    at = FONT - extract.EXE_BASE
    write('exe', at + HEADER, body[at:at + len(letters.bitmap())], letters.bitmap(), 'the font')

    for r in records:
        rid = r['id']
        fid, address = rid.split(':')
        address = int(address, 16)
        if rid not in english:
            problems.append(f'{rid}: no English')
            continue
        value = english[rid].encode('ascii') if insert.group(r, *fields) == 'assert' else insert.english(english[rid])
        if 'max' not in r:
            edits[int(fid)][address] = value
            continue
        jp, size = r['jp'].encode('cp932'), r['max']
        if rid == labels.CATEGORIES:
            write(MENU, CATEGORY_LIST - labels.BASE, jp.ljust(size, b'\0'), bytes(size), f'{rid} blanked')
            room = AFTER_LOOP - LIST_HOME
            if len(value) > room:
                problems.append(f'{rid}: {len(value)} bytes, room for {room}')
                continue
            loop = struct.pack('<6I', 0x3C13800D, 0x26730000 | LIST_HOME & 0xFFFF, 0x26720000 | len(value),
                               0x08000000 | (AFTER_LOOP & 0x0FFFFFFF) >> 2, 0, 0)
            new = loop.ljust(LIST_HOME - COPY_LOOP, b'\0') + value.ljust(room, b'\0')
            start = COPY_LOOP - labels.BASE
            old = bmlz.unpack(files[MENU])[start:start + len(new)]
            write(MENU, start, old, new, f'{rid} copy loop and list')
            continue
        if fid != 'exe':  # the overlay copies exactly the original's byte count
            value += letters.encode(' ' * (len(jp) - len(value)))
            if len(value) != len(jp):
                problems.append(f'{rid}: {len(value)} bytes, the overlay copies {len(jp)}')
                continue
        if len(value) > size:
            problems.append(f'{rid}: {len(value)} bytes, room for {size}')
            continue
        base = extract.EXE_BASE - HEADER if fid == 'exe' else extract.OVERLAY_BASE
        write('exe' if fid == 'exe' else int(fid), address - base, jp.ljust(size, b'\0'), value.ljust(size, b'\0'), rid)

    for address, (old, new) in LABEL_TABLES.items():
        write(MENU, address - labels.BASE, struct.pack('<8H', *old), struct.pack('<8H', *new), f'table {address:08x}')
    for address, (old, new) in LABEL_CODE.items():
        write(MENU, address - labels.BASE, struct.pack('<I', old), struct.pack('<I', new), f'code {address:08x}')

    for address, widths in PLACE_WIDTHS.items():
        old, new = (struct.pack(f'<{len(w)}H', *w) for w in widths)
        write(MAP, address - extract.OVERLAY_BASE, old, new, f'place widths {address:08x}')
    for address, (old, new) in PLACE_CODE.items():
        write(MAP, address - extract.OVERLAY_BASE, struct.pack('<I', old), struct.pack('<I', new), f'code {address:08x}')

    scripts = {}
    for fid, (_, table, items) in parsed.items():
        grown = copy.deepcopy(items)
        insert.widen(grown, edits[fid])
        scripts[fid] = table, grown, edits[fid]
    return problems, {**writes, 'scripts': scripts}


def check_exe(old, new, writes, overlays):
    if len(new) != len(old):
        return [f'EXE: {len(new)} bytes, originally {len(old)}']
    start = exe_offset(ROUTINES)
    area = range(start, start + ROUTINES_SIZE)
    problems = []
    if hashlib.sha1(new[area.start:area.stop]).hexdigest() != ROUTINES_SHA1:
        problems.append('EXE: the routines of tools/asm/letters.asm are not the ones listed')
    problems += [f'EXE: {line}' for line in romdiff.check(old, new, [area], writes)[0]]
    # a hook replaces two instructions: nothing may jump to the second
    inside = {address + 4 for address in HOOKS}
    for code, base in [(old[HEADER:], extract.EXE_BASE), *((d, extract.OVERLAY_BASE) for d in overlays)]:
        problems += [f'EXE: {pc:08x} branches into a hook at {target:08x}'
                     for pc, target in branch_targets(code, base) if target in inside]
    return problems


def check_overlay(fid, old, new, writes):
    if len(new) != len(old):
        return [f'{fid}: {len(new)} bytes, originally {len(old)}']
    problems = [f'{fid}: {line}' for line in romdiff.check(old, new, [], writes)[0]]
    if fid == MENU:
        problems += [f'{fid}: {pc:08x} branches into the replaced copy loop at {target:08x}'
                     for pc, target in branch_targets(old, labels.BASE)
                     if COPY_LOOP < target < AFTER_LOOP and not COPY_LOOP <= pc < AFTER_LOOP]
    return problems


def check_script(fid, before, after, want):
    """before, after: (bytes, entry table, items) of the original and the built file; want: the planned (table,
    items, {offset: English})."""
    _, old_table, old_items = before
    data, new_table, new_items = after
    table, grown, english = want
    if [x.op for x in old_items] != [x.op for x in new_items]:
        return [f'{fid}: the instructions changed']
    old_index = {x.at: i for i, x in enumerate(old_items)} | {old_items[-1].end: len(old_items)}
    new_index = {x.at: i for i, x in enumerate(new_items)} | {new_items[-1].end: len(new_items)}
    problems = []
    if [old_index[t] for t in old_table] != [new_index[t] for t in new_table]:
        problems.append(f'{fid}: the entry table points elsewhere')
    for old, wide, new in zip(old_items, grown, new_items):
        where = f'{fid}:{old.at:04x}'
        if [k for k, _ in old.args] != [k for k, _ in new.args]:
            problems.append(f'{where}: the operands changed')
            continue
        for n, ((kind, a), (_, w), (_, b)) in enumerate(zip(old.args, wide.args, new.args)):
            if kind == 'j':
                if old_index[a] != new_index[b]:
                    problems.append(f'{where}: a jump target moved to another instruction')
            elif kind in 'st':
                if b != english.get(old.at, a):
                    problems.append(f'{where}: the string is {b!r}, not {english.get(old.at, a)!r}')
            elif w != b:
                problems.append(f'{where}: operand {n} is not the planned one')
    if not problems and data != vm.assemble(table, grown, english):
        problems.append(f'{fid}: header, padding or offsets differ from the planned file')
    return problems


def children(data):
    """[(id, bytes)] of a preload bundle."""
    end = struct.unpack_from('<H', data, 2)[0] * 8
    table = list(struct.iter_unpack('<II', data[8:end]))
    ends = [at for _, at in table[1:]] + [len(data)]
    return [(fid, data[at:stop]) for (fid, at), stop in zip(table, ends)]


def check_bundle(key, old, new, changed):
    before, after = children(old), children(new)
    if old[:4] != new[:4] or [f for f, _ in before] != [f for f, _ in after]:
        return [f'{key}: the bundle lists other files']
    return [f'{key}: child {fid} is not ' + ('the new file' if fid in changed else 'the original')
            for (fid, a), (_, b) in zip(before, after)
            if b != (changed[fid] + bytes(-len(changed[fid]) % 4) if fid in changed else a)]


def file_table(data):
    """Every (id, first sector, size) BM.BIN lists, the closing zero entry and any repeat included."""
    count = struct.unpack_from('<H', data, 2)[0]
    return [struct.unpack_from('<3I', data, 12 + i * 12) for i in range(min(count, (len(data) - 12) // 12))]


def check_table(old_data, new_data):
    """Problems with the built archive's table and layout, before anything reads it as {id: bytes}."""
    old, new = file_table(old_data), file_table(new_data)
    problems = []
    if old_data[:12] != new_data[:12]:
        problems.append(f'BM.BIN: the header or file count changed: {len(new)} entries, originally {len(old)}')
    if [row[0] for row in old] != [row[0] for row in new]:
        problems.append('BM.BIN: the list of files or its order changed')
    if not new or new[-1] != (0, 0, 0):
        problems.append('BM.BIN: the table does not end with a zero entry')
    problems += [f'BM.BIN: {fid} is listed {n} times' for fid, n in Counter(row[0] for row in new).items() if n > 1]
    end, name = 12 + 12 * len(new), 'the table'
    for fid, sector, size in sorted(new[:-1], key=lambda row: row[1]):
        at = sector * bmarc.SECTOR
        if at < end:
            problems.append(f'BM.BIN: {fid} overlaps {name}')
        if not size or at + size > len(new_data):
            problems.append(f'BM.BIN: {fid} is empty or runs past the end')
        end, name = at + size, fid
    if not problems:
        files = {fid: new_data[sector * bmarc.SECTOR:][:size] for fid, sector, size in new[:-1]}
        if bmarc.pack(new_data[:12], files) != new_data:  # no room for a payload that no entry lists
            problems.append('BM.BIN: holds bytes outside the listed files, or the files are not packed in order')
    return problems


def check_archive(old_data, new_data, planned):
    problems = check_table(old_data, new_data)
    if problems:
        return problems, {}
    old, new = ({fid: data[at:at + size] for fid, at, size in bmarc.entries(data)} for data in (old_data, new_data))
    changed = {fid: new[fid] for fid in old if old[fid] != new[fid]}
    scripts, patched = extract.scripts(old), extract.scripts(new)
    drawn = gfx.patch(old)
    for fid, want in planned['scripts'].items():
        problems += check_script(fid, scripts[fid], patched[fid], want)
    for fid in extract.OVERLAYS:
        problems += check_overlay(fid, bmlz.unpack(old[fid]), bmlz.unpack(new[fid]), planned[fid])
    for fid, data in drawn.items():
        if new[fid] != data:
            problems.append(f'{fid}: not the image tools/gfx.py draws')
    for fid in old:
        if 60000 <= fid < 63000:  # unchanged ones too: a bundle left alone still serves the old file
            problems += check_bundle(fid, old[fid], new[fid], changed)
        elif fid in changed and fid not in scripts and fid not in extract.OVERLAYS and fid not in drawn:
            problems.append(f'{fid}: changed, and nothing should write it')
    return problems, changed


def japanese_runs(data):
    """[(offset, bytes)] of two or more cp932 kana or kanji in a row."""
    out, i = [], 0
    while i < len(data) - 1:
        j = i
        while j + 1 < len(data):
            code, low = data[j] << 8 | data[j + 1], data[j + 1]
            kana = 0x829F <= code <= 0x82F1 or 0x8340 <= code <= 0x8396
            kanji = (0x889F <= code <= 0x9FFC or 0xE040 <= code <= 0xEAA4) and 0x40 <= low <= 0xFC and low != 0x7F
            if not (kana or kanji):
                break
            j += 2
        if j - i >= 4:
            out.append((i, bytes(data[i:j])))
        i = max(j, i + 1)
    return out


def blank(data, ranges):
    out = bytearray(data)
    for start, stop in ranges:
        out[start:stop] = bytes(stop - start)
    return out


def proven(data, items, grown, english):
    """[(start, stop)] of a built script's bytes that check_script proves are not Japanese text: the planned English
    where it stands, and the offsets (entry table, string ends, jump targets) the reassembler writes."""
    out = [(0, struct.unpack_from('<H', data)[0])]
    for planned, item in zip(grown, items):
        at = item.at if item.op is None else item.at + 1
        for kind, value in item.args:
            if kind in 'st':
                start = at + 2 if kind == 's' else at
                if value == english.get(planned.at):
                    out.append((start, start + len(value)))
                if kind == 's':
                    out.append((at, at + 2))
                at = start + len(value)
            elif kind == 'j':
                out.append((at, at + 2))
                at += 2
            else:
                at += 1 if kind == 'b' else len(value)
    return out


def runs_in(data):
    """[(offset, bytes)] of Japanese: contiguous, or one character per record at an even gap (tools/spaced.py)."""
    plain = japanese_runs(data)
    covered = {i for at, run in plain for i in range(at, at + len(run))}
    out = list(plain)
    for phase in (0, 1):  # scripts are byte-packed: a record can start anywhere
        for at, gap, text in spaced.runs(data[phase:]):
            offsets = range(phase + at, phase + at + gap * len(text), gap)
            if not covered.issuperset(offsets):
                out.append((phase + at, b''.join(data[i:i + 2][::-1] for i in offsets)))
    return out


def found_japanese(exe, files, planned):
    """[(file, address, bytes)] left in the built program files and scripts outside what is proven. The address is in
    memory for the program files. In a script it is instruction+bytes: the original's offset of the instruction the
    run starts in, which a longer English elsewhere doesn't move. A spaced run's bytes are its characters put
    together."""
    masked = [(at, at + len(new)) for at, _, new, _ in planned['exe']]
    masked += [(exe_offset(a), exe_offset(b)) for a, b in extract.NOT_TEXT]  # glyphs and their tables: not strings
    masked.append((exe_offset(ROUTINES), exe_offset(ROUTINES) + ROUTINES_SIZE))
    out = [('exe', f'{extract.EXE_BASE + at:08x}', run) for at, run in runs_in(blank(exe, masked)[HEADER:])]
    for fid in extract.OVERLAYS:
        data = blank(bmlz.unpack(files[fid]), [(at, at + len(new)) for at, _, new, _ in planned[fid]])
        out += [(str(fid), f'{extract.OVERLAY_BASE + at:08x}', run) for at, run in runs_in(data)]
    for fid, (data, _, items) in extract.scripts(files).items():
        _, grown, english = planned['scripts'][fid]
        starts = [x.at for x in items]
        for at, run in runs_in(blank(data, proven(data, items, grown, english))):
            i = max(bisect.bisect_right(starts, at) - 1, 0)
            out.append((str(fid), f'{grown[min(i, len(grown) - 1)].at:04x}+{at - starts[i]}', run))
    return out


def retained():
    """{(file, address, bytes): reason} of docs/jp_left.tsv."""
    rows = [line.split('\t') for line in RETAINED.read_text(encoding='utf-8').splitlines()
            if line and not line.startswith('#')]
    return {(file, where, bytes.fromhex(run)): reason for file, where, run, reason in rows}


def check_japanese(exe, files, planned, keep):
    found = found_japanese(exe, files, planned)
    problems = [f'Japanese left in {f} at {where}: {run.hex()} {run.decode("cp932", "replace")}'
                for f, where, run in found if (f, where, run) not in keep]
    problems += [f'docs/jp_left.tsv: {f} {where} {run.hex()} is not there any more'
                 for f, where, run in set(keep) - set(found)]
    problems += [f'docs/jp_left.tsv: {f} {where} has no reason' for (f, where, _), why in keep.items()
                 if not why.strip()]
    # unreachable: nothing in the EXE or the run's own overlay points at a kept run, or at the blanked list
    codes = {'exe': (exe[HEADER:], extract.EXE_BASE),
             **{str(fid): (bmlz.unpack(files[fid]), extract.OVERLAY_BASE) for fid in extract.OVERLAYS}}
    pointed = {name: {value for _, value in references(*code)} for name, code in codes.items()}
    problems += [f'{f}: something points at the kept run at {where}' for f, where, _ in keep
                 if f in pointed and int(where, 16) in pointed['exe'] | pointed[f]]
    size = next(len(old) for _, old, _, name in planned[MENU] if name.endswith('blanked'))
    problems += [f'{name}: still points at the old category list, {value:08x}' for name in ('exe', str(MENU))
                 for value in pointed[name] if CATEGORY_LIST <= value < CATEGORY_LIST + size]
    return problems


def files_in(folder):
    return {p.relative_to(folder).as_posix(): p for p in folder.rglob('*') if p.is_file()}


def stale_cache(cache, original):
    """Problems if work/disc (what the other tools read) is not the dump's files. cache, original: unpack folders."""
    old, new = files_in(original), files_in(cache)
    return [f'work/disc/{name} differs from the dump: delete work/disc' for name in sorted(old)
            if name not in new or build.sha1(old[name]) != build.sha1(new[name])]


def unpack_image(cue, folder):
    folder.mkdir(parents=True)
    build.run([build.tool('dumpsxiso'), '-x', 'tree', '-s', 'layout.xml', str(cue)], folder)


def verify(original, built, records):
    """(problems, changed files of BM.BIN) comparing two unpacked discs."""
    old, new = files_in(original / 'tree'), files_in(built / 'tree')
    problems = [f'{name}: only on one of the two discs' for name in sorted(set(old) ^ set(new))]
    problems += [f'{name}: changed' for name in sorted(set(old) & set(new) - {'BM.BIN', EXE})
                 if build.sha1(old[name]) != build.sha1(new[name])]
    files, exe = bmarc.load(old['BM.BIN']), old[EXE].read_bytes()
    planned_problems, planned = plan(files, exe, records)
    problems += planned_problems
    overlays = [bmlz.unpack(files[fid]) for fid in extract.OVERLAYS]
    problems += check_exe(exe, new[EXE].read_bytes(), planned['exe'], overlays)
    archive_problems, changed = check_archive(old['BM.BIN'].read_bytes(), new['BM.BIN'].read_bytes(), planned)
    problems += archive_problems
    if changed:
        problems += check_japanese(new[EXE].read_bytes(), bmarc.load(new['BM.BIN']), planned, retained())
    return problems, changed


def main():
    check_rom.check()
    image = build.build()
    build.BUILD.mkdir(exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix='check-', dir=build.BUILD))
    original, built = folder / 'original', folder / 'built'
    build.unpack(original)
    unpack_image(image.with_suffix('.cue'), built)
    problems, changed = verify(original, built, insert.records())
    if (build.DISC / 'layout.xml').is_file():
        problems += stale_cache(build.DISC, original)
    polish = (ROOT / 'docs/polish.md').read_text(encoding='utf-8')
    problems += [f'docs/polish.md open: {line}' for line in polish.splitlines() if line.startswith('- [ ]')]
    shutil.rmtree(folder)
    for line in problems[:40]:
        print(line)
    if problems:
        print(f'disc check: FAILED, {len(problems)} problems')
        return 1
    print(f'disc check ok: {len(changed)} files of BM.BIN and the EXE differ, all as intended')
    return 0


if __name__ == '__main__':
    sys.exit(main())
