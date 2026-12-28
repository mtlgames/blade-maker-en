"""English for the text drawn as graphics (docs/re/graphics.md): redraws the images of BM.BIN at build time.

python -X utf8 tools/gfx.py [OUT_DIR]   write every redrawn image as <id>.png (default work/gfx/en)

Images are edited by palette index, so every palette that shows them keeps working. Item cards reuse the letters of
their own sheet; paper and brick behind removed Japanese is filled from the clean texture next to it.
"""
import hashlib
import os
import random
import struct
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import bmarc
import bmlz
import letters
import tim

ROOT = Path(__file__).resolve().parents[1]
CARD_FONT = ROOT / 'fonts/MedievalSharp.ttf'


class Picture:
    """A 4 or 8 bit TIM as palette indices."""

    def __init__(self, data):
        self.data = bytearray(data)
        mode, size = struct.unpack_from('<II', data, 4)
        assert mode & 8 and mode & 7 < 2, 'no palette'
        self.bits = 8 if mode & 7 else 4
        self.start = 8 + size + 12
        w, self.height = struct.unpack_from('<HH', data, self.start - 4)
        self.width = w * 16 // self.bits
        self.palette = [tim._colour(v) for v in struct.unpack_from('<%dH' % (1 << self.bits), data, 20)]

    def get(self, x, y):
        i = y * self.width + x
        if self.bits == 8:
            return self.data[self.start + i]
        return self.data[self.start + i // 2] >> 4 * (i & 1) & 15

    def set(self, x, y, value):
        i = y * self.width + x
        if self.bits == 8:
            self.data[self.start + i] = value
            return
        at, shift = self.start + i // 2, 4 * (i & 1)
        self.data[at] = self.data[at] & ~(15 << shift) | value << shift

    def grab(self, x, y, w, h):
        return [[self.get(x + i, y + j) for i in range(w)] for j in range(h)]

    def put(self, x, y, rows):
        for j, row in enumerate(rows):
            for i, v in enumerate(row):
                self.set(x + i, y + j, v)

    def fill(self, x, y, w, h, value):
        self.put(x, y, [[value] * w] * h)


def text_rows(text):
    """The game's English font (letters.py) as rows of 0/1, 7 px a letter."""
    rows = [[0] * (7 * len(text)) for _ in range(13)]
    for n, char in enumerate(text):
        for y, c in enumerate(letters.ROWS[char]):
            bits = int(c, 32)
            for x in range(5):
                rows[y][7 * n + x] = bits >> 4 - x & 1
    return rows


def ink(pic, x, y, rows, value):
    for j, row in enumerate(rows):
        for i, on in enumerate(row):
            if on:
                pic.set(x + i, y + j, value)


# ---- item cards: 8x8 letters, eight cells a name part, right-aligned in four columns ----
CELLS = 192  # y of the first name
CARDS = {  # image: rows of four names as drawn in the Japanese game, for the letters
    510: ('AKAGI KANNAGI SORYU SIRANUI', 'RYUZETU KUSANAGI LONG/SWORD BASTARD/SWORD',
          'BATTLE/SWORD GREAT/SWORD DUEL/BLADE YISRAEL'),
    511: ('SLASH/TAIL BORE/TAIL RAPTER/EDGE RED/SPINNEL', 'DRAGON/TAIL SPEAR BLUE/SPEAR STEEL/LANCE',
          'CRIMSON/LEAF SCREW/PILE HALBERT LUMBER/JACK'),
    512: ('DRAISEN SENTORN GENOCIDER SOUL/CRUSH', 'VECTOR SPIDER CAPTURED GRAVITON', 'EXPLODER - - -'),
    530: ('RED/POTION BLUE/POTION ELIXIR POWERD', 'PROVIDENCE AGENT GUARDIAN SUMMONER',
          'CRACKER BLUSTER DESTROYER GAUNTLETS'),
    531: ('METAL/FIST SESTECE HEAL/RING MORTAL/RING', 'PROTECT/RING SUIHASSEN MUSIC/PLAYER -'),
    540: ('IRON/ORE BLACK/ORE REY/STONE ADAMANT', 'STEEL BAIT/STEEL IO/METAL LUSTNUM',
          'HOLLOW/WOOD STEEL/OAK MIST/GLAZE DARK/BLOOD'),
    541: ('TWISTER ROA/SEED WHITE/PULM ROA/COTTON', 'JAVA/SCALE CHANDLER/SKULL GENBU/SHELL ESHUMIL/CLAW',
          'IKKAKU/TUSK ZEBURE/HORN - -'),
    542: ('CONSECRATED/WATER DIVINE/WATER ALPHET/OIL SPINNEL/OIL', 'PLUM/GEL ASHBEE/HONEY - -',
          'MISRIL SILVER/QUARTZ ORIHALCON METEOR/ROBE'),
}
NAMES = {  # (row, column): the corrected name (docs/decisions.md D9)
    510: {(0, 3): 'SHIRANUI', (1, 0): 'RYUZETSU'},
    511: {(0, 1): 'BOA/TAIL', (0, 2): 'RAPTOR/EDGE', (0, 3): 'RED/SPINNER', (2, 2): 'HALBERD'},
    512: {(0, 1): 'SENTON'},
    530: {(0, 3): 'POWERED', (2, 1): 'BLASTER'},
    531: {(0, 1): 'CESTUS'},
    540: {(0, 2): 'RAY/STONE', (1, 3): 'LUSTNIUM'},
    541: {(0, 2): 'WHITE/PLUM', (2, 1): 'ZEBUL/HORN'},
    542: {(0, 0): 'HOLY/WATER', (0, 3): 'SPINNER/OIL', (2, 0): 'MITHRIL', (2, 3): 'METEOR/DUST'},
}


def glyphs(pic, card):
    """{letter: 8x8 indices} from the names on a card sheet that sit on the plain grid (at most 8 letters)."""
    out = {}
    for row, names in enumerate(card):
        for column, name in enumerate(names.split()):
            for line, part in enumerate(name.split('/')):
                for i, char in enumerate(part):
                    if len(part) <= 8 and char != '-':
                        out.setdefault(char, pic.grab(64 * column + 8 * (8 - len(part) + i),
                                                      CELLS + 16 * row + 8 * line, 8, 8))
    return out


def cards(fid, pictures):
    pic = pictures(fid)
    have = glyphs(pic, CARDS[fid])
    spare = glyphs(pictures(511), CARDS[511])
    for (row, column), name in NAMES[fid].items():
        x, y = 64 * column, CELLS + 16 * row
        pic.fill(x, y, 64, 16, 0)
        for line, part in enumerate(name.split('/')):
            for i, char in enumerate(part):
                pic.put(x + 8 * (8 - len(part) + i), y + 8 * line, have.get(char) or spare[char])
    return pic


# ---- paper ----
def paper(pic, x, y, w, h, source, width):
    """Cover a rect with the clean paper of the same rows, from x = source on, mirrored back and forth."""
    for j in range(h):
        clean = [pic.get(source + i, y + j) for i in range(width)]
        clean += clean[::-1]
        for i in range(w):
            pic.set(x + i, y + j, clean[i % len(clean)])


def daily(fid, pictures):
    pic = pictures(fid)
    rows = ("Today's Sales", "Today's Customers", 'Current Funds', 'Current Assets', 'Current Debt')
    paper(pic, 206, 76, 13, 17, 130, 60)  # the counter for people
    for n, text in enumerate(rows):
        y = 57 + 19 * n
        paper(pic, 26, y, 102, 17, 130, 60)
        ink(pic, 29, y + 5, text_rows(text), 0xE)
    return pic


def weekly(fid, pictures):
    pic = pictures(fid)
    pic.put(47, 57, pic.grab(47, 76, 152, 17))  # the empty row below has the same paper
    title = "This Week's Best Sellers"
    ink(pic, 123 - 7 * len(title) // 2, 61, text_rows(title), 0xE)
    paper(pic, 215, 135, 14, 17, 130, 80)  # the counter for people
    paper(pic, 18, 135, 110, 17, 130, 80)
    ink(pic, 21, 139, text_rows("This Week's Customers"), 0xE)
    return pic


# ---- shop result ----
BOLD = {
    'P': '####. ##.## ##.## ##.## ##.## ####. ##... ##... ##... ##... ##...',
    'C': '.###. ##.## ##..# ##... ##... ##... ##... ##... ##..# ##.## .###.',
    'r': '.... .... .... ##.# #### ##.. ##.. ##.. ##.. ##.. ##..',
    'i': '## ## .. ## ## ## ## ## ## ## ##',
    'c': '.... .... .... .### ##.# ##.. ##.. ##.. ##.. ##.# .###',
    'e': '..... ..... ..... .###. ##.## ##.## ##### ##... ##... ##.## .###.',
    'o': '..... ..... ..... .###. ##.## ##.## ##.## ##.## ##.## ##.## .###.',
    's': '.... .... .... .### ##.. ##.. ###. .### ..## ..## ###.',
    't': '.... ##.. ##.. #### ##.. ##.. ##.. ##.. ##.. ##.. .###',
    'f': '.### ##.. ##.. #### ##.. ##.. ##.. ##.. ##.. ##.. ##..',
}
SHADES = (6, 6, 6, 6, 7, 7, 0xC, 8, 9, 0xA, 0xB)  # the gradient of the Japanese labels, top to bottom


def results(fid, pictures):
    pic = pictures(fid)
    for x, y, text in ((216, 16, 'Price'), (216, 32, 'Profit'), (88, 64, 'Cost')):
        pic.fill(x, y + 1, 34, 14, 0)
        pic.fill(x + 3, y, 31, 1, 0)  # left of here the first row holds the corner of a frame
        shapes = [BOLD[c].split() for c in text]
        at = x + (34 - sum(len(s[0]) + 1 for s in shapes) + 1) // 2
        dots = set()
        for shape in shapes:
            dots |= {(at + i, y + 2 + j) for j, row in enumerate(shape) for i, c in enumerate(row) if c == '#'}
            at += len(shape[0]) + 1
        for i, j in {(i + a, j + b) for i, j in dots for a in (-1, 0, 1) for b in (-1, 0, 1)} - dots:
            pic.set(i, j, 1)
        for i, j in dots:
            pic.set(i, j, SHADES[j - y - 2])
    return pic


# ---- the rest ----
def adventurers(fid, pictures):
    """The six names on the world map's plate."""
    pic = pictures(fid)
    pick = random.Random(fid)
    inks = {8, 0xF, 0xD, 0xE}
    names = ('Anita', 'Ylis', 'Eimie', 'Crave', 'Lasting', 'Ford')
    left, top, width, height = 24, 154, 63, 78
    clean = pic.grab(left, top, width, height)
    for j in range(height):
        for i in range(width):
            near = [clean[b][a] for b in range(max(0, j - 7), min(height, j + 8))
                    for a in range(max(0, i - 2), min(width, i + 3)) if clean[b][a] not in inks or i > 44 and
                    clean[b][a] in (0xD, 0xE)]
            pic.set(left + i, top + j, pick.choice(near) if near else clean[j][i])
    for n, name in enumerate(names):
        for bold in (0, 1):
            ink(pic, 55 - 7 * len(name) // 2 + bold, 157 + 13 * n - n // 2, text_rows(name), 8)
    return pic


def menu(fid, pictures):
    """The list title Halbert, and "(1 piece)" beside the prices of the recipe screen."""
    pic = pictures(fid)
    last = pic.grab(207, 96, 16, 16)
    pic.fill(87, 128, 1, 16, 0)  # the t starts a column early
    pic.put(88, 128, last)
    pic.fill(208, 0, 16, 9, 0)
    small = {'e': '... .#. #.# ##. .##', 'a': '... .## #.# #.# .##', 'c': '... .## #.. #.. .##', 'h': '#.. #.. ##. #.# #.#'}
    for n, char in enumerate('each'):
        ink(pic, 209 + 4 * n, 2, [[c == '#' for c in row] for row in small[char].split()], 1)
    return pic


def lettering(pics, lines, size, colour):
    """Draw lines (x, y, text) over a picture that may be cut into a left and a right part."""
    width = sum(p.width for p in pics)
    mask = Image.new('1', (width, pics[0].height))
    draw = ImageDraw.Draw(mask)
    draw.fontmode = '1'
    font = ImageFont.truetype(str(CARD_FONT), size)
    for x, y, text in lines:
        assert x + draw.textlength(text, font) <= width - 8, text
        draw.text((x, y), text, 1, font)
    at = 0
    for pic in pics:
        for y in range(pic.height):
            for x in range(pic.width):
                if mask.getpixel((at + x, y)):
                    pic.set(x, y, colour)
        at += pic.width


PLACES = {  # left image (the right one is the next id): lines
    6800: ((24, 84, 'A Quiet Corner of'), (44, 120, 'Arkham, City of Medicine')),
    6810: ((64, 102, 'The Road to Daland'),),
    6820: ((35, 102, 'Daland, the Royal Capital'),),
}


def place(fid, pictures):
    first = fid - fid % 10
    pics = [pictures(first), pictures(first + 1)]
    white = next(i for i, c in enumerate(pics[0].palette) if c[:3] == (248, 248, 248))
    for pic in pics:
        blank = next(i for i, c in enumerate(pic.palette) if c[3] == 0)
        assert pic.palette[white][:3] == (248, 248, 248)
        pic.fill(0, 0, pic.width, pic.height, blank)
    lettering(pics, PLACES[first], 22, white)
    return pics[fid % 10]


def notice(fid, pictures):
    """A leftover card of an early version."""
    pic = pictures(fid)
    white = next(i for i, c in enumerate(pic.palette) if c[:3] == (248, 248, 248))
    pic.fill(0, 0, pic.width, pic.height, pic.get(0, 0))
    text = ("That's all for now.", 'After this come character scenes', 'that introduce the regulars, run',
            'through the shop business, guide', 'you through weapon making, and', 'other events.')
    lettering([pic], [(24, 34 + 20 * i, line) for i, line in enumerate(text)], 17, white)
    return pic


KANA = ((245, 134, 8, 8), (253, 134, 8, 8), (261, 135, 8, 5), (269, 134, 7, 9), (276, 134, 8, 8), (284, 136, 7, 4),
        (291, 134, 7, 8), (298, 136, 8, 4))  # the small title under the logo, letter by letter


def logo(fid, pictures):
    """The English logo stays; the kana reading under it goes."""
    parts = [pictures(9994), pictures(9995)]
    pick = random.Random(9994)

    def part(x):
        return (parts[0], x) if x < 256 else (parts[1], x - 256)

    def light(x, y):
        pic, at = part(x)
        return sum(pic.palette[pic.get(at, y)][:3])

    dark = {(x, y) for a, b, w, h in KANA for x in range(a, a + w) for y in range(b, b + h) if light(x, y) < 190}
    dark.add((256, 140))
    clean = {}
    for x, y in dark:
        for reach in range(2, 12):  # the nearest brick of the same half (each half has its own palette)
            near = [(i, j) for i in range(x - reach, x + reach + 1) for j in range(max(134, y - reach), y + reach + 1)
                    if (i, j) not in dark and light(i, j) > 230 and (i < 256) == (x < 256)]
            if len(near) > 5:
                break
        i, j = pick.choice(near)
        clean[x, y] = part(i)[0].get(part(i)[1], j)
    for (x, y), value in clean.items():
        pic, at = part(x)
        pic.set(at, y, value)
    return parts[fid - 9994]


DRAW = {**{fid: cards for fid in NAMES}, 9850: daily, 9851: weekly, 9999: results, 9110: adventurers, 9801: menu,
        **{fid + n: place for fid in PLACES for n in (0, 1)}, 6000: notice, 9994: logo, 9995: logo}


def redraw(files):
    """{id: unpacked file with English} of every redrawn image."""
    return {fid: bytes(draw(fid, lambda n: Picture(bmlz.unpack(files[n]))).data) for fid, draw in DRAW.items()}


def patch(files):
    """{id: packed file} for the build."""
    jobs = {}
    for fid, data in redraw(files).items():
        assert files[fid].startswith(bmlz.MAGIC), fid
        jobs[fid] = data, int.from_bytes(files[fid][8:10], 'little')
    with ProcessPoolExecutor(4) as pool:
        return dict(zip(jobs, pool.map(pack, jobs.values())))


def pack(job):
    """The packed file, from build/gfx when the same bytes were packed before (packing all of them takes 40 s)."""
    data, tag = job
    key = hashlib.sha1(Path(bmlz.__file__).read_bytes() + tag.to_bytes(2, 'little') + data).hexdigest()
    kept = ROOT / 'build/gfx' / key
    packed = kept.read_bytes() if kept.is_file() else bmlz.compress(data, tag)
    assert bmlz.unpack(packed) == data
    if not kept.is_file():
        kept.parent.mkdir(parents=True, exist_ok=True)
        part = kept.with_name(f'{key}.{os.getpid()}')  # two builds may run at once: never leave half a file
        part.write_bytes(packed)
        os.replace(part, kept)
    return packed


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'work/gfx/en'
    out.mkdir(parents=True, exist_ok=True)
    for fid, data in redraw(bmarc.load()).items():
        tim.parse(data)[0].save(out / f'{fid}.png')
    print(f'{len(DRAW)} images in {out}')


if __name__ == '__main__':
    main()
