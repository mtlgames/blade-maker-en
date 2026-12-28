"""Build the disc and check that it differs from the original only where the build means to write.

python -X utf8 tools/disc_check.py

The built image is unpacked again and compared with the original's files:
- every file but BM.BIN and the EXE is identical
- the EXE: only the bytes tools/asm/letters.asm writes and the string slots of script/, each of which holds its
  Japanese in the original; no branch or jump lands inside a hooked instruction pair
- BM.BIN, entry by entry: scripts keep their instructions and jump targets (only choice windows grow) and every
  Japanese string is English; overlays change only inside their string slots and tools/labels.py's patches; images
  are tools/gfx.py's; preload bundles hold the same children, updated; everything else is identical
- docs/polish.md has no open line

A new kind of write must be added here, or this fails.
"""
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import bmarc
import bmlz
import build
import extract
import gfx
import insert
import labels
import letters
import romdiff
import vm

ROOT = build.ROOT
EXE = 'SLPS_017.95'
HEADER = 0x800  # of the PS-X EXE


def exe_offset(address):
    return address - extract.EXE_BASE + HEADER


def asm_ranges(size):
    """The EXE bytes the assembly writes: assembled over all-00 and all-FF images, every byte either run changed."""
    changed = set()
    for fill in (0x00, 0xFF):
        blank = bytes([fill]) * size
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / EXE).write_bytes(blank)
            (Path(folder) / 'letters.dat').write_bytes(letters.bitmap())
            subprocess.run([ROOT / 'tools/armips/armips.exe', ROOT / 'tools/asm/letters.asm', '-erroronwarning'],
                           check=True, cwd=folder)
            new = (Path(folder) / EXE).read_bytes()
        assert len(new) == size, 'the assembly grows the EXE'
        changed.update(i for i, byte in enumerate(new) if byte != fill)
    runs = []
    for i in sorted(changed):
        if runs and i == runs[-1].stop:
            runs[-1] = range(runs[-1].start, i + 1)
        else:
            runs.append(range(i, i + 1))
    return runs


def branch_targets(code, base):
    """(address, target) of every word of code that reads as a MIPS branch or jump."""
    for i, (word,) in enumerate(struct.iter_unpack('<I', code[:len(code) // 4 * 4])):
        pc, op = base + 4 * i, word >> 26
        if op in (2, 3):
            yield pc, pc & 0xF0000000 | (word & 0x3FFFFFF) << 2
        elif op in (1, 4, 5, 6, 7):
            yield pc, pc + 4 + 4 * ((word & 0xFFFF) - ((word & 0x8000) << 1))


def check_exe(old, new, records, overlays):
    if len(new) != len(old):
        return [f'EXE: {len(new)} bytes, originally {len(old)}']
    hooks = asm_ranges(len(old))
    allowed = list(hooks)
    problems = []
    for r in records:
        if not r['id'].startswith('exe:'):
            continue
        at = exe_offset(int(r['id'][4:], 16))
        jp = r['jp'].encode('cp932')
        if old[at:at + len(jp) + 1] != jp + b'\0':
            problems.append(f"{r['id']}: the original does not hold this string")
        allowed.append(range(at, at + r['max']))
    problems += [f'EXE: {line}' for line in romdiff.check(old, new, allowed, [])[0]]
    # a hook replaces two instructions: nothing may jump to the second
    inside = {extract.EXE_BASE + at - HEADER for run in hooks for at in range(run.start + 4, min(run.stop, run.start + 8))
              if run.stop - run.start <= 8}
    for code, base in [(old[HEADER:], extract.EXE_BASE), *((d, extract.OVERLAY_BASE) for d in overlays)]:
        problems += [f'EXE: {pc:08x} branches into a hook at {target:08x}'
                     for pc, target in branch_targets(code, base) if target in inside]
    return problems


def check_script(fid, before, after):
    _, old_table, old_items = before
    _, new_table, new_items = after
    if [x.op for x in old_items] != [x.op for x in new_items]:
        return [f'{fid}: the instructions changed']
    old_index = {x.at: i for i, x in enumerate(old_items)} | {old_items[-1].end: len(old_items)}
    new_index = {x.at: i for i, x in enumerate(new_items)} | {new_items[-1].end: len(new_items)}
    problems = []
    if [old_index[t] for t in old_table] != [new_index[t] for t in new_table]:
        problems.append(f'{fid}: the entry table points elsewhere')
    for old, new in zip(old_items, new_items):
        where = f'{fid}:{old.at:04x}'
        if [k for k, _ in old.args] != [k for k, _ in new.args]:
            problems.append(f'{where}: the operands changed')
            continue
        for n, ((kind, a), (_, b)) in enumerate(zip(old.args, new.args)):
            if kind == 'j':
                if old_index[a] != new_index[b]:
                    problems.append(f'{where}: a jump target moved to another instruction')
            elif kind in 'st' and extract.japanese(a):
                try:
                    letters.decode(b)
                except (AssertionError, StopIteration):
                    problems.append(f'{where}: not English: {b!r}')
            elif a != b:
                window = (old.op, n) in ((0x91, 3), (0xE9, 2), (0xEA, 2))
                if not (window and int.from_bytes(a, 'little') < int.from_bytes(b, 'little') <= 192):
                    problems.append(f'{where}: operand {n} changed')
    return problems


def overlay_ranges(fid, records):
    out = [range(at - extract.OVERLAY_BASE, at - extract.OVERLAY_BASE + r['max'])
           for r in records if 'max' in r and r['id'].startswith(f'{fid}:')
           for at in [int(r['id'].split(':')[1], 16)]]
    if labels.CATEGORIES.startswith(f'{fid}:'):
        spans = [(a, 16) for a in labels.TABLES] + [(a, 4) for a in (*labels.CODE, labels.START, labels.END)]
        spans.append((labels.COPY, labels.AFTER - labels.COPY))
        out += [range(a - labels.BASE, a - labels.BASE + size) for a, size in spans]
    return out


def check_overlay(fid, old, new, records):
    if len(new) != len(old):
        return [f'{fid}: {len(new)} bytes, originally {len(old)}']
    problems = [f'{fid}: {line}' for line in romdiff.check(old, new, overlay_ranges(fid, records), [])[0]]
    if labels.CATEGORIES.startswith(f'{fid}:'):
        problems += [f'{fid}: {pc:08x} branches into the replaced copy loop at {target:08x}'
                     for pc, target in branch_targets(old, labels.BASE)
                     if labels.COPY < target < labels.AFTER and not labels.COPY <= pc < labels.AFTER]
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


def check_archive(old_data, new_data, records):
    old, new = ({fid: data[at:at + size] for fid, at, size in bmarc.entries(data)} for data in (old_data, new_data))
    if list(old) != list(new) or old_data[:2] != new_data[:2] or old_data[4:12] != new_data[4:12]:
        return ['BM.BIN: the header or the list of files changed'], {}
    changed = {fid: new[fid] for fid in old if old[fid] != new[fid]}
    scripts, patched = extract.scripts(old), extract.scripts(new)
    drawn = gfx.patch(old)
    problems = []
    for fid in scripts:  # unchanged ones too: a Japanese string there was not inserted
        problems += check_script(fid, scripts[fid], patched[fid])
    for fid, data in drawn.items():
        if new[fid] != data:
            problems.append(f'{fid}: not the image tools/gfx.py draws')
    for fid in changed:
        if 60000 <= fid < 63000:
            problems += check_bundle(fid, old[fid], new[fid], changed)
        elif fid in extract.OVERLAYS:
            problems += check_overlay(fid, bmlz.unpack(old[fid]), bmlz.unpack(new[fid]), records)
        elif fid not in scripts and fid not in drawn:
            problems.append(f'{fid}: changed, and nothing should write it')
    return problems, changed


def files_in(folder):
    return {p.relative_to(folder).as_posix(): p for p in folder.rglob('*') if p.is_file()}


def main():
    image = build.build()
    records = insert.records()
    original, built = build.DISC / 'tree', build.BUILD / 'check'
    shutil.rmtree(built, ignore_errors=True)
    built.mkdir(parents=True)
    build.run([build.tool('dumpsxiso'), '-x', 'tree', '-s', 'layout.xml', str(image.with_suffix('.cue'))], built)
    old, new = files_in(original), files_in(built / 'tree')
    problems = [f'{name}: only on one of the two discs' for name in sorted(set(old) ^ set(new))]
    problems += [f'{name}: changed' for name in sorted(set(old) & set(new) - {'BM.BIN', EXE})
                 if build.sha1(old[name]) != build.sha1(new[name])]
    old_bm = old['BM.BIN'].read_bytes()
    files = bmarc.load(old['BM.BIN'])
    overlays = [bmlz.unpack(files[fid]) for fid in extract.OVERLAYS]
    problems += check_exe(old[EXE].read_bytes(), new[EXE].read_bytes(), records, overlays)
    archive_problems, changed = check_archive(old_bm, new['BM.BIN'].read_bytes(), records)
    problems += archive_problems
    polish = (ROOT / 'docs/polish.md').read_text(encoding='utf-8')
    problems += [f'docs/polish.md open: {line}' for line in polish.splitlines() if line.startswith('- [ ]')]
    shutil.rmtree(built)
    for line in problems[:40]:
        print(line)
    if problems:
        print(f'disc check: FAILED, {len(problems)} problems')
        return 1
    print(f'disc check ok: {len(changed)} of {len(files)} files of BM.BIN and the EXE differ, all as intended')
    return 0


if __name__ == '__main__':
    sys.exit(main())
