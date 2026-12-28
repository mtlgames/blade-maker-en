"""Redrawn graphics keep the original's size, palette and place in VRAM, and change only the rects of their lettering."""
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import bmarc  # noqa: E402
import bmlz  # noqa: E402
import gfx  # noqa: E402

pytestmark = pytest.mark.skipif(not bmarc.BM.is_file(), reason='needs the unpacked disc')

# image: (x, y, w, h) of each piece of lettering that is cleared and drawn anew
AREAS = {
    **{fid: [(64 * column, gfx.CELLS + 16 * row, 64, 16) for row, column in names] for fid, names in gfx.NAMES.items()},
    9850: [(26, 57 + 19 * n, 122, 17) for n in range(5)] + [(206, 76, 13, 17)],
    9851: [(39, 57, 168, 17), (18, 135, 150, 17), (215, 135, 14, 17)],
    9999: [(216, 16, 34, 15), (216, 32, 34, 15), (88, 64, 34, 15)],
    9110: [(24, 154, 63, 78)],
    9801: [(208, 0, 16, 9), (87, 128, 17, 16)],
    9994: gfx.KANA,  # the logo's left part, 256 wide; the second letter runs on into the right part
    9995: [(x - 256, y, w, h) for x, y, w, h in gfx.KANA],
}
WHOLE = {6000, 6800, 6801, 6810, 6811, 6820, 6821}  # cards of nothing but lettering
INK = {9850: {0xE}, 9851: {0xE}, 9110: {8}}  # the letters' index on paper; elsewhere all but the background, 0
SHADED = {9994, 9995}  # kana on bricks of the same colours: no index tells ink from brick; compared by eye, zoomed
NEIGHBOURS = {  # rects whose edge the original's ink does cross, and why nothing is left behind or cut
    (9801, 208, 0): 'the bracket stands against the frame of the icon on the left, which stays',
    (9999, 88, 64): 'the corner of a frame touches the outline of the label from above and stays',
}


def touching(pic, rect, ink):
    """Ink pixels just inside a rect that join ink just outside it: a stroke the rect cuts."""
    x, y, w, h = rect

    def on(i, j):
        if not (0 <= i < pic.width and 0 <= j < pic.height):
            return False
        return pic.get(i, j) in ink if ink else pic.get(i, j) != 0

    def inside(i, j):
        return x <= i < x + w and y <= j < y + h

    edge = {(i, j) for i in range(x, x + w) for j in (y, y + h - 1)} | {(i, j) for j in range(y, y + h) for i in (x, x + w - 1)}
    return sorted(p for p in edge if on(*p) and any(
        on(p[0] + a, p[1] + b) and not inside(p[0] + a, p[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1)))


@pytest.fixture(scope='module')
def images():
    files = bmarc.load()
    return {fid: (bmlz.unpack(files[fid]), data) for fid, data in gfx.redraw(files).items()}


def test_every_image_has_areas(images):
    assert set(images) == set(AREAS) | WHOLE


def test_only_the_lettering_changes(images):
    for fid, (old, new) in images.items():
        start = gfx.Picture(old).start
        assert len(new) == len(old) and new[:start] == old[:start] and new != old, fid
        if fid in WHOLE:
            continue
        a, b = gfx.Picture(old), gfx.Picture(new)
        stray = [(x, y) for y in range(a.height) for x in range(a.width) if a.get(x, y) != b.get(x, y)
                 and not any(i <= x < i + w and j <= y < j + h for i, j, w, h in AREAS[fid])]
        assert not stray, f'{fid}: changed outside its lettering: {stray[:9]}'


def test_no_stroke_is_cut(images):
    cut = {(fid, x, y): spots for fid, rects in AREAS.items() if fid not in SHADED for x, y, w, h in rects
           if (spots := touching(gfx.Picture(images[fid][0]), (x, y, w, h), INK.get(fid)))}
    assert set(cut) == set(NEIGHBOURS), cut
