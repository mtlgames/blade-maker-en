"""Phase 1 check: the facts in docs/re/ still hold against the unpacked disc. python -X utf8 tools/recon_check.py"""
import struct
import sys
from pathlib import Path

import bmarc
import bmlz
import survey
import tim

ROOT = Path(__file__).resolve().parents[1]
FONT_TABLES = {0x8007ACD4: 0x8140, 0x8007AD6C: 0x889F, 0x8007ADEC: 0x989F}
GRAPHICS = (9994, 9995, 9850, 9851, 9999, 9110, 6000, 6800, 6801, 6810, 6811, 6820, 6821)


def main():
    for name in ('README', 'disc', 'script', 'font', 'graphics'):
        assert (ROOT / f'docs/re/{name}.md').stat().st_size > 500, name

    exe = (ROOT / 'work/disc/tree/SLPS_017.95').read_bytes()
    for address, first in FONT_TABLES.items():
        assert struct.unpack_from('<H', exe, address - 0x80010000 + 0x800)[0] == first, hex(address)

    files = bmarc.load()
    strings = chars = 0
    for fid, raw in files.items():
        if 10000 <= fid < 20000:
            data = bmlz.unpack(raw)
            found = [survey.chars(data[a:b]) for a, b in survey.blocks(data)]
            strings += sum(1 for n in found if n)
            chars += sum(found)
    assert (strings, chars) == (18562, 143346), (strings, chars)

    for fid in GRAPHICS:
        assert tim.images(bmlz.unpack(files[fid])), fid

    tests = __import__('subprocess').run([sys.executable, '-X', 'utf8', '-m', 'pytest', '-q', 'tests/test_lz.py'],
                                         cwd=ROOT)
    assert tests.returncode == 0, 'LZ tests'
    print('recon ok')


if __name__ == '__main__':
    main()
