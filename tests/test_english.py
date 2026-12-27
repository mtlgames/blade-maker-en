"""The Latin font, marker codec, fixed fields and duplicate archive copies."""
import itertools
import struct
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import bmarc  # noqa: E402
import insert  # noqa: E402
import letters  # noqa: E402
import vm  # noqa: E402


def test_every_pair():
    font = letters.bitmap()
    assert len(font) == 96 * 16 and max(font) < 32
    assert not any(font[:16] + font[-16:])
    ascii_chars = ''.join(map(chr, range(32, 127)))
    assert len({font[i:i+16] for i in range(0, 95 * 16, 16)}) == 95
    for a, b in itertools.product(ascii_chars, ['', *ascii_chars]):
        encoded = letters.encode(a + b)
        assert len(encoded) == 2 and 0 not in encoded
        assert (encoded[1] in (0x9f, 0xff)) == (not b)
        assert letters.decode(encoded) == a + b
        assert vm.is_text(encoded)
    for bad in ['\n', 'A\x7f', 'É', 'é']:
        with pytest.raises(ValueError):
            letters.encode(bad)


def test_mixed_directives():
    assert insert.english('Odd{#70}x{@}100%') == letters.encode('Odd') + b'#70' + letters.encode('x') + b'@' + letters.encode('100%')
    # no doubled space before or after a coloured word, whatever the length of the text before it
    assert insert.english('are {#04}red{#10}.') == letters.encode('are ') + b'#04' + letters.encode('red.') + b'#10'
    assert insert.english('make are {#04}red') == letters.encode('make are') + b'#04' + letters.encode(' red')
    with pytest.raises(ValueError):
        insert.english('{#INVALID}')
    slot = bytearray(b'Hello\0\xff')
    insert.slot(slot, 0, 5, b'Test')
    assert slot == b'Test\0\0\xff'
    with pytest.raises(ValueError):
        insert.slot(slot, 0, 5, b'longer')


def test_show_groups():
    buf = bytearray(b'\2\0')
    for value in (b'#10', b'\x82\xa0', b'#30', b'\x82\xa2'):
        buf.extend(struct.pack('<BH', 0x95, len(buf) + 3 + len(value)) + value)
    show = len(buf)
    buf += struct.pack('<BI', 0x97, 3)
    items = vm.disassemble(buf)[1]
    assert vm.messages(items) == [(show, vm.strings(items))]


def test_bundles():
    header = struct.pack('<HHI', 0, 4, 0)
    tail = b'abcdDUMMY\0\0\0'
    old = header + struct.pack('<6I', 11111, 32, 10, 36, 59999, 40) + b'old\0' + tail
    files = {60000: old, 11111: b'old', 10: b'abcd'}
    assert not dict(bmarc.bundles(files, {}))
    new = dict(bmarc.bundles(files, {11111: b'longer'}))[60000]
    assert new == header + struct.pack('<6I', 11111, 32, 10, 40, 59999, 44) + b'longer\0\0' + tail
