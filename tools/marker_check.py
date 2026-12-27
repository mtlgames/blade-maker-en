"""Build and audit all ID replacements, boot the disc and check measured widths."""
import concurrent.futures
import csv
import re
import struct
import subprocess
import sys
from pathlib import Path

import bmarc
import bmlz
import build
import extract
import insert
import letters
import probes
import units
import vm
from skill import SCRIPTS

ROOT = build.ROOT
STAGE = build.BUILD / 'stage'


def audit():
    """Read the bytes back independently, using the relocated instruction order and fixed addresses."""
    original, _ = extract.sources()
    tree = STAGE / 'tree'
    patched = bmarc.load(tree / 'BM.BIN')
    exe = (tree / 'SLPS_017.95').read_bytes()
    assert exe[0x7a000 - 0xf800:0x7a600 - 0xf800] == letters.bitmap()
    before = extract.scripts(original)
    after = extract.scripts(patched)
    readback = {}
    for fid, (_, _, items) in before.items():
        new_items = after[fid][2]
        assert [x.op for x in items] == [x.op for x in new_items], fid
        for (at, old), (_, new) in zip(vm.strings(items), vm.strings(new_items), strict=True):
            if extract.japanese(old):
                readback[f'{fid}:{at:04x}'] = new
            else:
                assert old == new
    for fid in extract.OVERLAYS:
        original_data = bmlz.unpack(original[fid])
        new_data = bmlz.unpack(patched[fid])
        assert len(original_data) == len(new_data)
        for address in extract.OVERLAY_STRINGS.get(fid, ()):
            at = address - extract.OVERLAY_BASE
            readback[f'{fid}:{address:08x}'] = new_data[at:original_data.index(0, at)]
    copies = 0
    for fid, data in patched.items():
        if fid < 60000:
            continue
        end = struct.unpack_from('<H', data, 2)[0] * 8
        for child, at in struct.iter_unpack('<II', data[8:end]):
            if child in before:
                assert data.startswith(patched[child], at), (fid, child)
                copies += 1
    assert copies == 9, copies
    with (STAGE / 'markers.tsv').open(encoding='utf-8') as f:
        report = list(csv.DictReader(f, delimiter='\t'))
    assert len(report) == 19730 == len({r['tag'] for r in report})
    for r, m in zip(insert.records(), report, strict=True):
        key = r['id']
        if key.startswith('exe:'):
            pos = int(key[4:], 16) - extract.EXE_BASE + 0x800
            value = exe[pos:exe.index(0, pos)]
        else:
            value = readback.pop(key)
        assert key == m['id'] and value.hex() == m['encoded'] and m['tag'] in letters.decode(value), key
    assert not readback
    print(f"{len(report)} distinct IDs verified including slots, plus {copies} script copies in preload bundles")


def visible(text, jp):
    """Cell input to boxes.py. D and H numbers use the game's full-width figures."""
    width = 0
    out = []
    parts = insert.CONTROL.split(text) if jp else re.split(r'\{([^{}]+)\}', text)
    for i, s in enumerate(parts):
        if i % 2 == 0:
            out.append(s)
        elif s == '@':
            out.append(r'\n')
        elif s.startswith('%'):
            width = int(s[-1])
        elif s.startswith('H'):
            out.append('９' * (width or 4))
        elif s.startswith('D'):
            out.append('９９')
        elif s.startswith('I'):
            out.append('W' * 16)
    return ''.join(out)


# Native tutorial calls to 0x80030E94, a3 in pairs, ordered by entry index starting at 10.
HELP = {
    'sales-help': (8, 14, 14, 8, 8, 8, 8, 16, 15, 14, 11, 7, 12),
    'forge-help': (9, 12, 11, 10, 13, 9, 13, 9, 9, 12, 10, 13),
}


def help_limits(parsed):
    """{id: letters per row} of the tutorial windows."""
    fields = insert.fields(parsed)
    out = {}
    for r in insert.records():
        kind = insert.group(r, *fields)
        if kind in HELP:
            fid, offset = r['id'].split(':')
            entry = parsed[int(fid)][1].index(int(offset, 16)) + 1
            out[r['id']] = 2 * HELP[kind][entry - 10]
    return out


def field_shot(scene):
    dest = probes.OUT / ('field-' + scene)
    args = [sys.executable, '-X', 'utf8', str(Path(SCRIPTS) / 'emu.py'), 'build/blade_maker_en.cue',
            '--out', str(dest), '--debugger', '--frames', '4400', '--shots', '3300', '--smoke',
            '--script', 'tools/debug/warp.lua', '--script', 'tools/debug/fields.lua',
            '--var', f"SCENE='{scene}'"]
    if scene == '2530':
        args.extend(['--var', 'BAZAAR=1', '--var', probes.JOBS[scene][2]])
    subprocess.run(args, check=True, cwd=ROOT)
    if 'field ' not in (dest / 'log.txt').read_text():
        sys.exit(f'{scene}: field probe missed')


def export(path):
    parsed = extract.scripts(extract.sources()[0])
    fields = insert.fields(parsed)
    english = units.expand(insert.records(), lambda r: insert.group(r, *fields))
    rows = ['#id\tgroup\tjp\ten']
    limits = ['#id\tletters']
    helps = help_limits(parsed)
    wide = {}  # an option's string -> the width the build gives its window
    for fid, (_, _, items) in parsed.items():
        insert.widen(items, {int(k[6:], 16): insert.english(v) for k, v in english.items() if k.startswith(f'{fid}:')})
        for ask, options, _ in insert.choice_boxes(items):
            wide.update({f'{fid}:{at:04x}': int.from_bytes(ask.args[3][1], 'little') for at in options})
    for r in insert.records():
        kind = insert.group(r, *fields)
        if kind == 'assert':  # printf console, no screen box
            continue
        if kind.startswith('choice'):
            kind = f"choice{wide[r['id']]}"
        jp = visible(r['jp'], True)
        en = visible(english.get(r['id'], ''), False)
        if kind == 'detail':  # no breaks stored: units.expand pads each row, the game wraps every DETAIL letters
            en = r'\n'.join(en[i:i + units.DETAIL] for i in range(0, len(en), units.DETAIL))
        if kind in HELP:
            limit = helps[r['id']]
            limits.append(f"{r['id']}\t{limit}")
            if max([len(s) * 2 for s in jp.split(r'\n')] + [len(s) for s in en.split(r'\n')]) > limit:
                sys.exit(f"{r['id']}: exceeds {limit} letters in help window")
        if kind == 'speaker':
            jp, _, jp_body = jp.partition(r'\n')
            en, _, en_body = en.partition(r'\n')
            if jp_body or en_body:
                rows.append('\t'.join([r['id'] + '#2', 'dialogue', jp_body, en_body]))
        rows.append('\t'.join([r['id'], kind, jp, en]))
    path.write_text('\n'.join(rows) + '\n', encoding='utf-8')
    path.with_name('help-limits.tsv').write_text('\n'.join(limits) + '\n', encoding='utf-8')
    print(f'{len(rows)-1} player-facing fields exported')


def main():
    disc = build.build(markers=True)
    print('marker disc', build.sha1(disc), flush=True)
    audit()
    export(STAGE / 'widths.tsv')
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(SCRIPTS) / 'emu.py'), str(disc.with_suffix('.cue')),
                    '--out', 'work/qa/marker-smoke', '--route', 'tools/routes/boot.txt', '--smoke'],
                   cwd=ROOT, check=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        extra = [pool.submit(field_shot, scene) for scene in ('2530', '1310_stock_list')]
        probes.run()
        for task in extra:
            task.result()
    probes.tour()
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(SCRIPTS) / 'boxes.py'), str(STAGE / 'widths.tsv'),
                    'docs/boxes.tsv'], check=True, cwd=ROOT)


if __name__ == '__main__':
    main()
