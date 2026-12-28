"""Build and audit all ID replacements, boot the disc and check measured widths."""
import concurrent.futures
import csv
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
import screens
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
    assert len(report) == 19731 == len({r['tag'] for r in report})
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


def main():
    disc = build.build(markers=True)
    print('marker disc', build.sha1(disc), flush=True)
    audit()
    screens.export(STAGE / 'widths.tsv')
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(SCRIPTS) / 'emu.py'), str(disc.with_suffix('.cue')),
                    '--out', 'work/qa/marker-smoke', '--route', 'tools/routes/boot.txt', '--smoke'],
                   cwd=ROOT, check=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        extra = [pool.submit(field_shot, scene) for scene in ('2530', '1310_stock_list')]
        probes.run()
        for task in extra:
            task.result()
    probes.tour()
    subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'tools/boxes.py'), str(STAGE / 'widths.tsv'),
                    'docs/boxes.tsv'], check=True, cwd=ROOT)


if __name__ == '__main__':
    main()
