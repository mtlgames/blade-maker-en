"""Build the disc image.

python -X utf8 tools/build.py              the patched disc: build/blade_maker_en.cue + .bin
python -X utf8 tools/build.py --identity   unpack and repack with no edits; fails unless the image is the original

Both check the dump against rom.sha1 first. The disc is unpacked with dumpsxiso, BM.BIN is rebuilt from its files
and mkpsxiso writes the image. The patched build unpacks once into work/disc; the identity build always unpacks anew.
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

import bmarc
import check_rom
import gfx
import insert

ROOT = Path(__file__).resolve().parents[1]
CUE = ROOT / 'rom/Blade Maker (Japan).cue'
DISC = ROOT / 'work/disc'
BUILD = ROOT / 'build'
NAME = 'blade_maker_en'


def tool(name):
    found = sorted((ROOT / 'tools/mkpsxiso').glob(f'*/{name}*'))
    if not found:
        sys.exit(f'{name} not found: python -X utf8 tools/skill.py fetch_emu.py mkpsxiso')
    return str(found[-1])


def run(args, cwd):
    done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, errors='replace')
    if done.returncode:
        sys.exit(f'{Path(args[0]).name} failed:\n{done.stdout}{done.stderr}')


def unpack(folder):
    """Original disc -> folder/tree + folder/layout.xml."""
    folder.mkdir(parents=True, exist_ok=True)
    # -x must stay relative: it is written verbatim into layout.xml, which mkpsxiso resolves from its own folder
    run([tool('dumpsxiso'), '-x', 'tree', '-s', 'layout.xml', str(CUE)], folder)


def archive(data, replace):
    """BM.BIN rebuilt with the files in replace ({id: bytes}) swapped in."""
    files = {fid: data[off:off + size] for fid, off, size in bmarc.entries(data)}
    unknown = set(replace) - set(files)
    if unknown:
        sys.exit(f'no such file in BM.BIN: {sorted(unknown)}')
    files.update(replace)
    return bmarc.pack(data[:12], files)


def image(folder, out_bin, out_cue):
    """folder/tree + folder/layout.xml -> disc image."""
    run([tool('mkpsxiso'), '-y', '-q', '-o', str(out_bin), '-c', str(out_cue), 'layout.xml'], folder)


def sha1(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f, 'sha1').hexdigest()


def identity(folder=BUILD / 'identity'):
    """Unpack, repack unchanged, compare with the dump. Returns the path of the rebuilt .bin."""
    check_rom.check()
    shutil.rmtree(folder, ignore_errors=True)
    unpack(folder)
    bm = folder / 'tree/BM.BIN'
    original = bm.read_bytes()
    rebuilt = archive(original, {})
    if rebuilt != original:
        sys.exit('identity: BM.BIN rebuilt from its files differs from the original')
    bm.write_bytes(rebuilt)
    out = folder / 'identity.bin'
    image(folder, out, folder / 'identity.cue')
    want = sha1(CUE.with_suffix('.bin'))
    got = sha1(out)
    if got != want:
        sys.exit(f'identity: rebuilt disc SHA-1 {got}, original {want}')
    return out


def build(markers=False):
    """The patched disc, optionally substituting ID probes for the English."""
    check_rom.check()
    if not (DISC / 'layout.xml').is_file():
        unpack(DISC)
    stage = BUILD / 'stage'
    shutil.rmtree(stage, ignore_errors=True)
    shutil.copytree(DISC / 'tree', stage / 'tree')
    shutil.copyfile(DISC / 'layout.xml', stage / 'layout.xml')
    bm = stage / 'tree/BM.BIN'
    files = bmarc.load(bm)
    changes = insert.patch(stage / 'tree', files, markers)
    changes.update(gfx.patch(files))
    changes.update(bmarc.bundles(files, changes))
    bm.write_bytes(archive(bm.read_bytes(), changes))
    image(stage, BUILD / f'{NAME}.bin', BUILD / f'{NAME}.cue')
    return BUILD / f'{NAME}.bin'


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--identity', action='store_true', help='rebuild the original and compare byte for byte')
    parser.add_argument('--markers', action='store_true', help='exercise every slot with an ID')
    args = parser.parse_args()
    if args.identity:
        out = identity()
        print(f'identity ok: {out.relative_to(ROOT)} is byte-identical to the dump (SHA-1 {sha1(out)})')
    else:
        out = build(args.markers)
        print(f'built {out.relative_to(ROOT)} (SHA-1 {sha1(out)})')


if __name__ == '__main__':
    main()
