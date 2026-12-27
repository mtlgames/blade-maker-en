"""The script VM codec, and script/ against the game's files (skipped on a clone without the unpacked disc)."""
import struct
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import bmarc  # noqa: E402
import extract  # noqa: E402
import vm  # noqa: E402


def constant(n):
    return struct.pack('<HH', n, 0x8000)


def script():
    """Two entries (code, then a string); code with a string, a jump over it and a choice table."""
    code = bytearray()
    at = 4 + 2  # header: length, two entries
    code += b'\x95' + struct.pack('<H', at + 3 + 2) + b'\x82\xa0'  # 95: inline string
    jump = at + len(code)
    code += b'\x96' + constant(0) * 2 + constant(2) + constant(1)  # choice with two targets
    code += struct.pack('<HH', at, jump)
    code += b'\x64' + struct.pack('<H', at)
    text = at + len(code)
    return struct.pack('<HHH', 6, at, text) + bytes(code) + b'#10\x82\xa2'


def test_assemble_moves_every_offset():
    data = script()
    table, items = vm.disassemble(data)
    assert vm.assemble(table, items) == data
    first, last = vm.strings(items)[0][0], vm.strings(items)[-1][0]
    grown = vm.assemble(table, items, {first: b'\x82\xa0' * 5, last: b'A much longer line'})
    again_table, again = vm.disassemble(grown)
    assert [text for _, text in vm.strings(again)] == [b'\x82\xa0' * 5, b'A much longer line']
    assert again_table == [table[0], table[1] + 8]
    assert [v for i in again for k, v in i.args if k == 'j'] == [6, again[1].at, 6]


def test_assemble_rejects_unknown_ids():
    table, items = vm.disassemble(script())
    with pytest.raises(vm.Bad):
        vm.assemble(table, items, {1: b'x'})


@pytest.mark.skipif(not bmarc.BM.exists(), reason='no unpacked disc')
def test_script_folder_matches_the_game():
    assert extract.check() == []
