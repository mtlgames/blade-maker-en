"""BM.BIN, the game's one data archive.

u16 0, u16 count, 8 zero/size bytes, then count entries of (id, first sector, size). The game loads a file by id
(base + number: 10000s and 12000s script, 30000s sound, ...).
"""
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BM = ROOT / 'work/disc/tree/BM.BIN'
SECTOR = 2048


def entries(data):
    """[(id, offset, size)] in table order."""
    count = struct.unpack_from('<H', data, 2)[0]
    out = []
    for i in range(count):
        fid, sector, size = struct.unpack_from('<3I', data, 12 + i * 12)
        if size:
            out.append((fid, sector * SECTOR, size))
    return out


def load(path=BM):
    """{id: bytes}."""
    data = Path(path).read_bytes()
    return {fid: data[off:off + size] for fid, off, size in entries(data)}
