"""PS1 TIM images in BM.BIN.

python -X utf8 tools/tim.py sheets OUT_DIR   render every TIM of every file to labelled contact sheets
"""
import struct
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import bmarc
import bmlz


def _colour(v):
    return ((v & 31) << 3, (v >> 5 & 31) << 3, (v >> 10 & 31) << 3, 0 if v == 0 else 255)


def parse(d, at=0):
    """(image or None, end offset) of the TIM at d[at:]; None when d[at:] is not one."""
    if d[at:at + 4] != b'\x10\0\0\0' or len(d) < at + 20:
        return None, at
    flags = struct.unpack_from('<I', d, at + 4)[0]
    if flags & ~0xB or flags & 7 > 3:
        return None, at
    mode, pos, clut = flags & 7, at + 8, []
    if flags & 8:
        size, _, _, w, h = struct.unpack_from('<IHHHH', d, pos)
        if size < 12 or pos + size > len(d) or size < 12 + w * h * 2:
            return None, at
        clut = [_colour(v) for v in struct.unpack_from('<%dH' % w, d, pos + 12)] if h else []
        pos += size
    if pos + 12 > len(d):
        return None, at
    size, _, _, w, h = struct.unpack_from('<IHHHH', d, pos)
    if size < 12 or size < 12 + w * h * 2 or pos + 12 + w * h * 2 > len(d) or not w or not h or w > 1024 or h > 512:
        return None, pos + size if size >= 12 else at
    data = d[pos + 12:pos + 12 + w * h * 2]
    width = w * (4, 2, 1, 0)[mode] if mode < 3 else w * 2 // 3
    img = Image.new('RGBA', (width, h))
    if mode == 0:
        clut = clut or [(i * 17,) * 3 + (255,) for i in range(16)]
        px = [clut[n % len(clut)] for b in data for n in (b & 15, b >> 4)]
    elif mode == 1:
        clut = clut or [(i,) * 3 + (255,) for i in range(256)]
        px = [clut[b % len(clut)] for b in data]
    elif mode == 2:
        px = [_colour(v) for (v,) in struct.iter_unpack('<H', data)]
    else:
        px = [tuple(data[y * w * 2 + x * 3:y * w * 2 + x * 3 + 3]) + (255,) for y in range(h) for x in range(width)]
    img.putdata(px)
    return img, pos + size


def images(d):
    """[(offset, image)] of every TIM in a file, found at any 4-byte boundary."""
    out, at = [], 0
    while True:
        at = d.find(b'\x10\0\0\0', at)
        if at < 0:
            return out
        img, end = parse(d, at) if at % 4 == 0 else (None, at)
        if img:
            out.append((at, img))
            at = max(end, at + 4)
        else:
            at += 1


def unpack(x):
    return bmlz.decompress(x)[0] if x[:4] == bmlz.MAGIC[:4] else x


def sheets(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    cells = []
    for fid, raw in sorted(bmarc.load().items()):
        for at, img in images(unpack(raw)):
            cells.append((f'{fid}@{at:x} {img.width}x{img.height}', img))
    print(len(cells), 'images')
    W, H = 1280, 1600
    n, x, y, row, index = 0, 0, 0, 0, []
    page = Image.new('RGB', (W, H), (90, 0, 90))
    for label, img in cells:
        tw, th = img.size
        if tw > 320:
            tw, th = 320, max(1, th * 320 // tw)
        cw, ch = max(tw, 110), th + 12
        if x + cw > W:
            x, y, row = 0, y + row + 4, 0
        if y + ch > H:
            page.save(out / f'sheet{n:03d}.png')
            n, x, y, row = n + 1, 0, 0, 0
            page = Image.new('RGB', (W, H), (90, 0, 90))
        ImageDraw.Draw(page).text((x, y), label, fill=(255, 255, 0))
        small = img.resize((tw, th))
        page.paste(small, (x, y + 11), small)
        index.append(f'sheet{n:03d}\t{label}')
        x, row = x + cw + 4, max(row, ch)
    page.save(out / f'sheet{n:03d}.png')
    (out / 'index.tsv').write_text('\n'.join(index) + '\n', encoding='utf-8')
    print(n + 1, 'sheets in', out)


if __name__ == '__main__':
    if sys.argv[1:2] == ['sheets']:
        sheets(sys.argv[2])
    else:
        sys.exit(__doc__)
