"""Recon survey: where the Japanese text is (BM.BIN files and the EXE). python -X utf8 tools/survey.py"""
import collections
import re
import struct

import bmarc
import bmlz

JP = re.compile('[ぁ-ヶ一-鿿]')
SJIS_RUN = re.compile(rb'(?:[\x81-\x84\x87-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc]|[\x20-\x7e\n]){4,}')


def unpack(x):
    return bmlz.decompress(x)[0] if x[:4] == bmlz.MAGIC[:4] else x


def blocks(d):
    """(start, end) of every 0x95 inline string: 95 <u16 end> <bytes>, end = offset of the next instruction."""
    for i in range(len(d) - 4):
        if d[i] != 0x95:
            continue
        end = struct.unpack_from('<H', d, i + 1)[0]
        if not i + 3 < end <= len(d) or 0 in d[i + 3:end]:
            continue
        try:
            d[i + 3:end].decode('cp932')
        except UnicodeDecodeError:
            continue
        yield i + 3, end


def chars(b):
    return len(JP.findall(b.decode('cp932', 'replace')))


def main():
    files = bmarc.load()
    total = collections.Counter()
    loose = []
    for fid, raw in sorted(files.items()):
        if not 10000 <= fid < 20000:
            continue
        d = unpack(raw)
        inside = sum(chars(d[a:b]) for a, b in blocks(d))
        spans = list(blocks(d))
        total['files'] += 1
        total['strings'] += sum(1 for a, b in spans if chars(d[a:b]))
        total['chars'] += inside
        rest = bytearray(d)
        for a, b in spans:
            rest[a:b] = bytes(b - a)
        for m in SJIS_RUN.finditer(bytes(rest)):
            if chars(m.group()) >= 3:
                loose.append((fid, m.start(), m.group().decode('cp932', 'replace')))
    print(dict(total))
    print('Japanese outside 0x95 blocks:', len(loose), 'in files', sorted({f for f, _, _ in loose})[:40])
    for row in loose[:30]:
        print(row)


if __name__ == '__main__':
    main()
