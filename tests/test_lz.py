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
