"""Extract every string of the game to script/*.json, and check the extraction.

    python -X utf8 tools/extract.py           write script/ (existing English is kept; a changed Japanese line fails)
    python -X utf8 tools/extract.py --check   roundtrip and coverage against the original files

Three sources (docs/re/script.md):
  script/<file>.json   the script files 10000-19994 of BM.BIN; id <file>:<offset of the string's instruction>
  script/exe.json      names and messages in the EXE, in fixed slots; id exe:<address>
  script/overlay.json  menu strings of the code overlays 19995-19999, in fixed slots; id <file>:<address>
A record: id, jp, en; ctx = the directives (speaker window, colour) before it in its message; msg = the message that
shows it; max = the bytes its slot can hold. Strings without a two-byte character are directives: not extracted.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import bmarc
import bmlz
import vm

ROOT = Path(__file__).resolve().parents[1]
TREE = ROOT / 'work/disc/tree'
OUT = ROOT / 'script'

SCRIPTS = range(10000, 19995)
OVERLAYS = range(19995, 20000)
EXE_BASE = 0x80010000
OVERLAY_BASE = 0x800C4428

# name tables of the EXE: (table, first record, records, record size, name field size including its NUL).
# The field is the part every record of the table leaves zero after the name: byte 17 is data in some of them.
TABLES = [('enemy', 0x8004D5E0, 40, 34, 17), ('item', 0x8004E524, 70, 32, 17), ('material', 0x8004EDE4, 40, 24, 17)]
RODATA = (0x80010000, 0x80010540)  # developer error messages
# 800103d8: "the CD is wrong", loaded at 8001b2e0; it follows a switch table, so the walk over RODATA can't see it
EXE_MORE = (0x800103d8, 0x80092508, 0x80092558)
OVERLAY_STRINGS = {19995: (0x800C4564, 0x800C4654),
                   19998: (0x800C4448, 0x800C4528, 0x800C4588, 0x800C45E8, 0x800C4684, 0x800C46C4)}
NOT_TEXT = [(0x8004F22C, 0x8007AE80),  # glyph bitmaps and their range tables
            (0x8007AF92, 0x8007B088), (0x8007B7F2, 0x8007B8E8)]  # two copies of a u16 table that passes for kana

KANA = re.compile(rb'(?:\x82[\x9f-\xf1]|\x83[\x40-\x96]|[\x81\x88-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc]){2,}')


def japanese(data):
    """Whether bytes are cp932 text with a two-byte character."""
    try:
        return len(data.decode('cp932')) < len(data)
    except UnicodeDecodeError:
        return False


def scripts(files):
    """{file: (bytes, entry offsets, items)}."""
    out = {}
    for fid, raw in sorted(files.items()):
        if fid in SCRIPTS:
            data = bmlz.unpack(raw)
            out[fid] = (data, *vm.disassemble(data))
    return out


def script_records(fid, items):
    out = []
    for msg, group in vm.messages(items):
        ctx = ''
        for at, raw in group:
            if not japanese(raw):
                ctx += raw.decode('cp932')
                continue
            record = {'id': f'{fid}:{at:04x}', 'jp': raw.decode('cp932'), 'en': ''}
            if ctx:
                record['ctx'] = ctx
                ctx = ''
            if msg is not None:
                record['msg'] = f'{msg:04x}'
            out.append(record)
    return out


def slot(data, base, address):
    """(string bytes, bytes the slot can hold): a NUL-terminated string and the zero padding after it."""
    start = address - base
    end = data.index(b'\0', start)
    after = end
    while after < len(data) and data[after] == 0:
        after += 1
    return data[start:end], (after - start) // 4 * 4 - 1 if after - start >= 4 else end - start


def exe_records(exe):
    body = exe[0x800:]
    out = []

    def add(address, raw, size, **extra):
        out.append({'id': f'exe:{address:08x}', 'jp': raw.decode('cp932'), 'en': '', 'max': size, **extra})

    start, stop = RODATA
    address = start
    while address < stop:
        raw, size = slot(body, EXE_BASE, address)
        # the messages sit between switch tables, which can decode too
        if japanese(raw) and all(c.isprintable() or c == '\u3000' for c in raw.decode('cp932')):
            add(address, raw, size)
        address = (address + len(raw) + 4) // 4 * 4
    for table, first, count, step, field in TABLES:
        for i in range(count):
            address = first + i * step
            name = body[address - EXE_BASE:address - EXE_BASE + field]
            raw = name.split(b'\0')[0]
            if any(name[len(raw):]):
                sys.exit(f'exe:{address:08x}: the {table} name field is not {field} bytes')
            if raw:
                add(address, raw, field - 1, table=table)
    for address in EXE_MORE:
        add(address, *slot(body, EXE_BASE, address))
    return out


def overlay_records(files):
    out = []
    for fid, addresses in OVERLAY_STRINGS.items():
        data = bmlz.unpack(files[fid])
        for address in addresses:
            raw, size = slot(data, OVERLAY_BASE, address)
            out.append({'id': f'{fid}:{address:08x}', 'jp': raw.decode('cp932'), 'en': '', 'max': size})
    return out


def sources():
    """The original archive and EXE, unpacking the disc first if needed."""
    if not (TREE / 'BM.BIN').is_file():
        import build
        import check_rom
        check_rom.check()
        build.unpack(build.DISC)
    return bmarc.load(TREE / 'BM.BIN'), (TREE / 'SLPS_017.95').read_bytes()


def extract(files, exe, parsed=None):
    """{script/ file name: [records]}."""
    out = {}
    for fid, (_, _, items) in (parsed or scripts(files)).items():
        records = script_records(fid, items)
        if records:
            out[f'{fid}.json'] = records
    out['exe.json'] = exe_records(exe)
    out['overlay.json'] = overlay_records(files)
    return out


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, records):
    path.write_text(json.dumps(records, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')


def dump(out=OUT):
    out.mkdir(exist_ok=True)
    tables = extract(*sources())
    for name, records in tables.items():
        path = out / name
        if path.is_file():
            old = {r['id']: r for r in read(path)}
            for record in records:
                prior = old.pop(record['id'], None)
                if prior and prior['jp'] != record['jp']:
                    sys.exit(f"{record['id']}: the Japanese changed; script/{name} is left as it was")
                if prior:
                    record.update({k: v for k, v in prior.items() if k not in ('jp', 'ctx', 'msg', 'max', 'table')})
            lost = [i for i, r in old.items() if r['en']]
            if lost:
                sys.exit(f'script/{name} has English for ids no longer extracted: {lost[:5]}')
        write(path, records)
    total = sum(map(len, tables.values()))
    chars = sum(len(r['jp']) for records in tables.values() for r in records)
    print(f'script/: {len(tables)} files, {total} strings, {chars} characters')


def uncovered(data, spans):
    """[(offset, text)] of kana runs in data outside the (start, end) spans."""
    rest = bytearray(data)
    for a, b in spans:
        rest[a:b] = bytes(b - a)
    out = []
    for match in KANA.finditer(bytes(rest)):
        text = match.group().decode('cp932', 'ignore')
        if sum('ぁ' <= c <= 'ヶ' for c in text) >= 2:
            out.append((match.start(), text))
    return out


def check(out=OUT):
    """Problems found: stale script/ files, strings that don't roundtrip, Japanese left outside them."""
    files, exe = sources()
    parsed = scripts(files)
    tables = extract(files, exe, parsed)
    problems = []
    for name in sorted({p.name for p in out.glob('*.json')} | set(tables)):
        have = [(r['id'], r['jp']) for r in read(out / name)] if (out / name).is_file() else []
        if have != [(r['id'], r['jp']) for r in tables.get(name, [])]:
            problems.append(f'script/{name} does not match the game: run tools/extract.py')
    if problems:
        return problems
    for fid, (data, table, items) in parsed.items():
        texts = {int(r['id'].split(':')[1], 16): r['jp'].encode('cp932') for r in tables.get(f'{fid}.json', [])}
        if vm.assemble(table, items, texts) != data:
            problems.append(f'{fid}: encode(decode()) differs from the original')
        # every offset must follow its string when lengths change
        grown = {at: raw + b'@@' for at, raw in vm.strings(items)}
        again = vm.disassemble(vm.assemble(table, items, grown))[1]
        shape = [(i.op, [v for k, v in i.args if k in 'vrpbx']) for i in items]
        if [(i.op, [v for k, v in i.args if k in 'vrpbx']) for i in again] != shape:
            problems.append(f'{fid}: the script changes shape when its strings grow')
        elif [raw for _, raw in vm.strings(again)] != list(grown.values()):
            problems.append(f'{fid}: strings differ after relocation')
        spans = [(i.end - len(v), i.end) for i in items for k, v in i.args if k in 'st' and japanese(v)]
        problems += [f'{fid}:{at:04x}: not extracted: {text}' for at, text in uncovered(data, spans)]

    def slots(records, data, base):
        spans = []
        for record in records:
            at = int(record['id'].split(':')[1], 16) - base
            raw = record['jp'].encode('cp932')
            if data[at:at + len(raw) + 1] != raw + b'\0' or len(raw) > record['max']:
                problems.append(f"{record['id']}: slot differs from the original")
            spans.append((at, at + len(raw)))
        return spans

    body = exe[0x800:]
    spans = slots(tables['exe.json'], body, EXE_BASE) + [(a - EXE_BASE, b - EXE_BASE) for a, b in NOT_TEXT]
    problems += [f'exe:{EXE_BASE + at:08x}: not extracted: {text}' for at, text in uncovered(body, spans)]
    for fid in OVERLAYS:
        data = bmlz.unpack(files[fid])
        records = [r for r in tables['overlay.json'] if r['id'].startswith(f'{fid}:')]
        problems += [f'{fid}:{OVERLAY_BASE + at:08x}: not extracted: {text}'
                     for at, text in uncovered(data, slots(records, data, OVERLAY_BASE))]
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--check', action='store_true', help='roundtrip and coverage test')
    if not parser.parse_args().check:
        dump()
        return 0
    problems = check()
    for line in problems[:20]:
        print(line)
    print(f'extract check: FAILED ({len(problems)})' if problems else 'extract check: ok')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
