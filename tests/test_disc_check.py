"""tools/disc_check.py rejects each kind of stray write (needs the unpacked disc and armips)."""
import struct
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import bmarc  # noqa: E402
import bmlz  # noqa: E402
import disc_check  # noqa: E402
import extract  # noqa: E402
import insert  # noqa: E402
import labels  # noqa: E402
import letters  # noqa: E402

ARMIPS = disc_check.ROOT / 'tools/armips/armips.exe'
pytestmark = pytest.mark.skipif(not (bmarc.BM.is_file() and ARMIPS.is_file()), reason='needs the disc and armips')


def flip(data, at):
    out = bytearray(data)
    out[at] ^= 1
    return bytes(out)


@pytest.fixture(scope='module')
def files():
    return bmarc.load()


def test_exe(files):
    exe = (bmarc.BM.parent / disc_check.EXE).read_bytes()
    records = insert.records()
    assert disc_check.check_exe(exe, exe, records, []) == []
    code = disc_check.exe_offset(0x80033118)  # the entry point
    assert 'outside' in disc_check.check_exe(exe, flip(exe, code), records, [])[-1]
    jump = bytearray(exe)  # into the delay slot of the first hook
    struct.pack_into('<I', jump, code,0x08000000 | (0x8001d4e8 & 0x0FFFFFFF) >> 2)
    assert any('into a hook' in p for p in disc_check.check_exe(bytes(jump), bytes(jump), records, []))


def test_script(files):
    parsed = extract.scripts(files)
    fid, (data, table, items) = next((f, p) for f, p in parsed.items()
                                     if any(k == 's' and extract.japanese(v) for x in p[2] for k, v in x.args))
    problems = disc_check.check_script(fid, parsed[fid], parsed[fid])
    assert problems and all('not English' in p for p in problems)
    translated = {x.at: letters.encode('Hi') for x in items for k, v in x.args if k in 'st' and extract.japanese(v)}
    new = disc_check.vm.assemble(table, items, translated)
    assert disc_check.check_script(fid, parsed[fid], (new, *disc_check.vm.disassemble(new))) == []
    assert disc_check.check_script(fid, parsed[fid], (new, table, items[:-1]))


def test_overlay(files):
    records = insert.records()
    old = bmlz.unpack(files[19998])
    assert disc_check.check_overlay(19998, old, old, records) == []
    assert disc_check.check_overlay(19998, old, flip(old, 0), records)
    assert disc_check.check_overlay(19998, old, flip(old, labels.START - labels.BASE), records) == []


def test_bundle(files):
    key, child = next((key, fid) for key, data in files.items() if 60000 <= key < 63000
                      for fid, _ in disc_check.children(data) if fid in files)
    new = bytes(files[child]) + b'new!'
    rebuilt = dict(bmarc.bundles(files, {child: new}))[key]
    assert disc_check.check_bundle(key, files[key], rebuilt, {child: new}) == []
    assert disc_check.check_bundle(key, files[key], files[key], {child: new})
    assert disc_check.check_bundle(key, files[key], rebuilt, {})
