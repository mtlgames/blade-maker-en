"""The LZ decoder against the whole archive (skipped on a clone without the unpacked disc)."""
import struct
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import bmarc  # noqa: E402
import bmlz  # noqa: E402


def test_literals_and_end_marker():
    # flag word 0b100_0111: three literals, then "0 0 byte=0xFF 0 0" = end of stream
    stream = bmlz.MAGIC + bytes(7) + struct.pack('<H', 0x0007) + b'abc' + b'\xff'
    assert bmlz.decompress(stream)[0] == b'abc'


def test_compress_roundtrip():
    text = b'sword of the blade maker. ' * 30
    # every token kind: literals, both 2-byte copies, near and far copies, long lengths and long runs
    samples = [b'', b'a', b'abab', bytes(5000), text, bytes(range(256)) * 40,
               b'xy' + bytes(range(3, 250)) + b'xy' + text + bytes(9000) + text + b'\x01\x02\x03' * 400]
    for data in samples:
        stream = bmlz.compress(data, tag=0x1234)
        assert bmlz.decompress(stream) == (data, len(stream))
        assert stream[8:10] == b'\x34\x12'
        assert struct.unpack_from('<H', stream, 11)[0] == len(data) & 0xFFFF
    assert len(bmlz.compress(bytes(5000))) < 200


@pytest.mark.skipif(not bmarc.BM.exists(), reason='no unpacked disc')
def test_recompressed_scripts_unpack_and_do_not_grow():
    files = bmarc.load()
    for fid in (10000, 10500, 11100, 12600, 19997):
        data = bmlz.decompress(files[fid])[0]
        stream = bmlz.compress(data)
        assert bmlz.decompress(stream) == (data, len(stream)), fid
        assert len(stream) <= len(files[fid]), fid


@pytest.mark.skipif(not bmarc.BM.exists(), reason='no unpacked disc')
def test_every_packed_file_unpacks_exactly():
    packed = {fid: x for fid, x in bmarc.load().items() if x.startswith(bmlz.MAGIC)}
    assert len(packed) == 818
    off = []
    for fid, x in packed.items():
        out, used = bmlz.decompress(x)
        assert used == len(x), fid
        if len(out) & 0xFFFF != struct.unpack_from('<H', x, 11)[0]:
            off.append((fid, len(out)))
    assert off == [(12430, 6026)]
