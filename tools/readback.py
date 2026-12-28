"""Read the English back from a screenshot, letter by letter, to compare it with what the build put on the disc.

The build's own font (tools/letters.py) draws solid 7x13 cells in a few colours, so a cell of the screen either is a
letter exactly or it isn't. Used by tools/tour.py on every page of dialogue.
"""
import re

from PIL import Image

import letters

CELL, ROW = 7, 14
FIGURE = '\x7f'  # a cell that isn't one of our letters: the game's own full-width figures (H and D numbers)
DIRECTIVE = re.compile(r'#[0-9A-Fa-f]{2}|![0-9]|P[-0-9]|%[-Z0][0-9]|;')
VARIABLE = re.compile(r'[HID]\d+')


def glyphs():
    """{ink positions: letter}"""
    font = letters.bitmap()
    out = {}
    for n in range(1, 95):
        rows = font[16 * n:16 * n + 13]
        out[frozenset((x, y) for y, row in enumerate(rows) for x in range(5) if row >> (4 - x) & 1)] = chr(32 + n)
    return out


GLYPHS = glyphs()


def cell(pixels, left, top):
    """The letter of one cell, ' ' for no ink, FIGURE for ink that is no letter. pixels: {colour: set of (x, y)}."""
    seen = False
    for ink in pixels.values():
        here = [(x, y) for y in range(13) for x in range(CELL) if (left + x, top + y) in ink]
        if here:
            seen = True
            shift = letter_shift(here)
            if shift is not None:
                return shift
    return FIGURE if seen else ' '


def letter_shift(here):
    """The letter whose ink this is, wherever in the cell the font's five columns start."""
    for dx in (0, 1, 2):
        found = GLYPHS.get(frozenset((x - dx, y) for x, y in here))
        if found:
            return found
    return None


def rows(shot, box, colours):
    """The text rows of a window: box = (x, y, width, height) as the game keeps it."""
    image = Image.open(shot).convert('RGB')
    x0, y0, wide, high = box
    data = image.load()
    pixels = {c: set() for c in colours}
    for y in range(y0, min(y0 + high, image.height)):
        for x in range(x0, min(x0 + wide, image.width)):
            if data[x, y] in pixels:
                pixels[data[x, y]].add((x, y))
    return [''.join(cell(pixels, x0 + CELL * n, y0 + ROW * r) for n in range(wide // CELL)).rstrip()
            for r in range(high // ROW)]


def expected(strings, cells):
    """The rows a message makes on screen: broken at @ and after `cells` character cells. A drawn number or name is
    left as FIGURE."""
    out, used = [''], 0
    for raw in strings:
        at = 0
        while at < len(raw):
            if raw[at] >= 0x80:
                if used >= cells:
                    out.append('')
                    used = 0
                pair = raw[at:at + 2]
                out[-1] += letters.decode(pair) if 0xA0 <= pair[0] <= 0xCF else FIGURE * 2
                used += 1
                at += 2
            elif raw[at] == 0x40:
                out.append('')
                used = 0
                at += 1
            else:
                text = raw[at:at + 6].decode('ascii', 'ignore')
                m = VARIABLE.match(text)
                if m:
                    out[-1] += FIGURE
                    at += len(m[0])
                else:
                    m = DIRECTIVE.match(text)
                    at += len(m[0]) if m else 1
    return out


def noisy(want, got):
    """Whether a row read off the see-through strip is the row expected. The picture behind can hold pixels of the
    text's own colour (snow): a cell that is no letter may be any cell, but three quarters of the letters must read."""
    want, wide = want.rstrip(), max(len(want.rstrip()), len(got))
    pairs = list(zip(want.ljust(wide), got.ljust(wide)))
    letters_read = sum(a == b for a, b in pairs if a != ' ')
    return all(a == b or FIGURE in (a, b) for a, b in pairs) and letters_read * 4 >= 3 * len(want.replace(' ', ''))


def same(want, got):
    """Whether a row on screen is the row expected; drawn numbers and names match anything."""
    if FIGURE not in want:
        return want.rstrip() == got
    pattern = '.*'.join(map(re.escape, re.split(FIGURE + '+', want.rstrip())))
    return re.fullmatch(pattern, got) is not None
