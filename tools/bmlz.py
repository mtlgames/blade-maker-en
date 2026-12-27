"""Blade Maker's LZ ("ik" streams in BM.BIN), transcribed from the EXE's unpacker at 0x8001F648.

Header, 13 bytes: 9d 89 69 6b, u16 0x65, u16 packed size, u16 unknown, u8 0, u16 unpacked size (low 16 bits).
Stream: 16-bit LE flag words read LSB first, mixed with data bytes. The next word is fetched as soon as the last bit
of the current one is consumed (before the data byte that bit selects). Offsets are negative from the output end.

  1                      literal byte
  0 0 byte 0             copy 2 at byte-256; offset -1 is the escape: next bit 0 = end of stream, 1 = nothing
  0 0 byte 1 d e f       copy 2 at byte-256-256-(0x400 if not d)-(0x200 if not e)-(0x100 if not f)
  0 1 byte <far> <len>   copy 3 or more; the far bits extend the offset, the len bits give the length
"""
import struct

MAGIC = bytes.fromhex('9d89696b6500')
HEADER = 13


class _Reader:
    def __init__(self, data, pos):
        self.data, self.pos = data, pos
        self.fill()

    def fill(self):
        self.flags = self.byte() | self.byte() << 8
        self.left = 16

    def byte(self):
        self.pos += 1
        return self.data[self.pos - 1]

    def bit(self):
        r = self.flags & 1
        self.flags >>= 1
        self.left -= 1
        if not self.left:
            self.fill()
        return r


def _far_offset(r, offset):
    high = 0
    if not r.bit():
        high = 0x100
    if not r.bit():
        offset -= 0x200
        if not r.bit():
            high <<= 1
            if not r.bit():
                high += 0x100
            offset -= 0x200
            if not r.bit():
                high <<= 1
                if not r.bit():
                    high += 0x100
                offset -= 0x400
                if not r.bit():
                    offset -= 0x800
                    n = r.bit()
                    high <<= 1
                    if not n:
                        high += 0x100
    return offset - high


def _length(r):
    for n in (3, 4, 5, 6):
        if r.bit():
            return n
    if r.bit():
        return 8 if r.bit() else 7
    if r.bit():
        return r.byte() + 0x11
    n = 13 if r.bit() else 9
    if r.bit():
        n += 2
    if r.bit():
        n += 1
    return n


def decompress(x):
    """Return (output, bytes of x consumed)."""
    if x[:6] != MAGIC:
        raise ValueError('not an ik stream')
    r = _Reader(x, HEADER)
    out = bytearray()
    while True:
        if r.bit():
            out.append(r.byte())
            continue
        if r.bit():
            offset = _far_offset(r, r.byte() - 256)
            length = _length(r)
        else:
            offset = r.byte() - 256
            length = 2
            if r.bit():
                offset -= 0x100
                if not r.bit():
                    offset -= 0x400
                if not r.bit():
                    offset -= 0x200
                if not r.bit():
                    offset -= 0x100
            elif offset == -1:
                if r.bit():
                    continue
                return bytes(out), r.pos
        start = len(out) + offset
        if start < 0:
            raise ValueError(f'offset {offset} before the start at output {len(out)}')
        for k in range(length):
            out.append(out[start + k])
