"""Blade Maker's LZ ("ik" streams in BM.BIN), transcribed from the EXE's unpacker at 0x8001F648.

Header, 13 bytes: 9d 89 69 6b, u16 0x65, u16 body size (file - 13), u16 tag (the unpacker never reads it), u8 0,
u16 unpacked size (low 16 bits).
Stream: 16-bit LE flag words read LSB first, mixed with data bytes. The next word is fetched as soon as the last bit
of the current one is consumed (before the data byte that bit selects). Offsets are negative from the output end.

  1                      literal byte
  0 0 byte 0             copy 2 at byte-256; offset -1 is the escape: next bit 0 = end of stream, 1 = nothing
  0 0 byte 1 d e f       copy 2 at byte-256-256-(0x400 if not d)-(0x200 if not e)-(0x100 if not f)
  0 1 byte <far> <len>   copy 3 or more; the far bits extend the offset, the len bits give the length

compress() picks the cheapest parse. Like the original packer it never emits a match that overlaps its own output,
so its streams ask nothing new of the game. It does not reproduce the original bytes: the build keeps the original
packed file wherever the content is unchanged.
"""
import struct

MAGIC = bytes.fromhex('9d89696b6500')
HEADER = 13
MAX_LENGTH = 272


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


class _Out:
    """Fragment decoder input that replays a chosen bit path, for building the encoder's tables."""

    def __init__(self, bits):
        self.bits, self.i = bits, 0

    def bit(self):
        self.i += 1
        return self.bits[self.i - 1]  # IndexError: the path is too short

    def byte(self):
        return 0


def _codes(fragment):
    """{value a decoder fragment returns: the bits that make it return it}."""
    codes, todo = {}, [()]
    while todo:
        path = todo.pop()
        try:
            codes[fragment(_Out(path))] = path
        except IndexError:
            todo += [path + (0,), path + (1,)]
    return codes


# offset bits by 256-byte page (0..31); length bits by length (3..17, 17 being the escape to a length byte)
_FAR_BITS = {-value // 256: bits for value, bits in _codes(lambda r: _far_offset(r, 0)).items()}
_LENGTH_BITS = _codes(_length)


class _Writer:
    def __init__(self, header):
        self.out = bytearray(header)
        self.reserve()

    def reserve(self):
        self.at, self.count, self.flags = len(self.out), 0, 0
        self.out += bytes(2)

    def bit(self, b):
        self.flags |= b << self.count
        self.count += 1
        if self.count == 16:
            struct.pack_into('<H', self.out, self.at, self.flags)
            self.reserve()

    def bits(self, seq):
        for b in seq:
            self.bit(b)

    def byte(self, v):
        self.out.append(v)

    def finish(self):
        struct.pack_into('<H', self.out, self.at, self.flags)
        return self.out


def _matches(data, p):
    """[(shortest, longest, offset)]: for each length range, a near earlier copy that ends before p."""
    found, low = [], 2
    limit = min(MAX_LENGTH, len(data) - p)
    start = max(0, p - 8192)
    while low <= limit:
        # probe past the next length: on a long run each step would otherwise add a single byte (270 searches)
        probe = min(low + low // 8, limit)
        i = data.rfind(data[p:p + probe], start, p)
        if i < 0 and probe > low:
            probe = low
            i = data.rfind(data[p:p + probe], start, p)
        if i < 0:
            break
        # first differing byte from the XOR of both tails (much faster than a byte loop)
        stop = min(limit, p - i)
        differ = (int.from_bytes(data[i + probe:i + stop], 'little')
                  ^ int.from_bytes(data[p + probe:p + stop], 'little'))
        end = probe + ((differ & -differ).bit_length() - 1) // 8 if differ else stop
        found.append((low, end, i - p))
        low = end + 1
    return found


def _length_cost(n):
    return len(_LENGTH_BITS[n]) if n < 17 else len(_LENGTH_BITS[17]) + 8


def unpack(data):
    """A BM.BIN file's content: decompressed if it is packed."""
    return decompress(data)[0] if data[:4] == MAGIC[:4] else data


def compress(data, tag=0):
    """Pack data into an ik stream (tag: the header's u16 at offset 8, keep the original file's)."""
    data = bytes(data)
    n = len(data)
    length_cost = [0, 0, 0] + [_length_cost(k) for k in range(3, MAX_LENGTH + 1)]
    cost = [0] * (n + 1)  # bits needed to code data[p:]
    choice = [(1, 0)] * n
    for p in range(n - 1, -1, -1):
        best, pick = 9 + cost[p + 1], (1, 0)
        for low, high, offset in _matches(data, p):
            if low == 2:
                if offset >= -2304:
                    bits = (11 if offset >= -256 else 14) + cost[p + 2]
                    if bits < best:
                        best, pick = bits, (2, offset)
                low = 3
            base = 10 + len(_FAR_BITS[(-offset - 1) // 256])
            # every short length, then only the longest: trying all 272 costs more time than it saves bytes
            lengths = list(range(low, min(high, 40) + 1)) + ([high] if high > 40 else [])
            for k in lengths:
                bits = base + length_cost[k] + cost[p + k]
                if bits < best:
                    best, pick = bits, (k, offset)
        cost[p], choice[p] = best, pick

    w = _Writer(MAGIC + bytes(HEADER - len(MAGIC)))
    p = 0
    while p < n:
        length, offset = choice[p]
        if length == 1:
            w.bit(1)
            w.byte(data[p])
        elif length == 2:
            w.bits((0, 0))
            if offset >= -256:
                w.byte(256 + offset)
                w.bit(0)
            else:
                page, rest = divmod(-offset - 257, 256)
                w.byte(255 - rest)
                w.bit(1)
                w.bits((not page & 4, not page & 2, not page & 1))
        else:
            w.bits((0, 1))
            page, rest = divmod(-offset - 1, 256)
            w.byte(255 - rest)
            w.bits(_FAR_BITS[page])
            w.bits(_LENGTH_BITS[min(length, 17)])
            if length >= 17:
                w.byte(length - 17)
        p += length
    w.bits((0, 0))
    w.byte(0xFF)
    w.bits((0, 0))
    out = w.finish()
    struct.pack_into('<HHBH', out, len(MAGIC), (len(out) - HEADER) & 0xFFFF, tag, 0, n & 0xFFFF)
    return bytes(out)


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
