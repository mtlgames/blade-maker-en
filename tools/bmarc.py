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


def bundles(files, edits):
    """Update preload archives too. Byte offsets from the start, count includes header, last entry DUMMY."""
    for key, data in files.items():
        if not 60000 <= key < 63000:
            continue
        start = struct.unpack_from('<H', data, 2)[0] * 8
        entries = list(struct.iter_unpack('<II', data[8:start]))
        if not any(fid in edits for fid, _ in entries):
            continue
        assert entries[0][1] == start and entries[-1][0] == 59999
        out = bytearray(data[:start])
        for i, (fid, at) in enumerate(entries):
            end = entries[i + 1][1] if i + 1 < len(entries) else len(data)
            struct.pack_into('<I', out, 12 + i * 8, len(out))
            if fid in edits:
                assert data[at:end].startswith(files[fid])
                out += edits[fid]
                out += bytes(-len(out) % 4)
            else:
                out += data[at:end]
        yield key, bytes(out)


def pack(header, files):
    """BM.BIN from its first 12 bytes and {id: bytes} in table order: sector-aligned, back to back, zero padded."""
    count = len(files) + 1  # the table ends with a zero entry
    out = bytearray(header[:2]) + struct.pack('<H', count) + header[4:12]
    sector = -(-(12 + count * 12) // SECTOR)
    for fid, data in files.items():
        out += struct.pack('<3I', fid, sector, len(data))
        sector += -(-len(data) // SECTOR)
    out += bytes(12)
    for data in files.values():
        out += bytes(-len(out) % SECTOR)
        out += data
    out += bytes(-len(out) % SECTOR)
    return bytes(out)
