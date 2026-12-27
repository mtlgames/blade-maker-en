"""Redrawn graphics keep the original's size, palette and place in VRAM, and change only what they should."""
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import bmarc  # noqa: E402
import bmlz  # noqa: E402
import gfx  # noqa: E402

pytestmark = pytest.mark.skipif(not bmarc.BM.is_file(), reason='needs the unpacked disc')


def changed(old, new):
    """(left, top, right, bottom) of the pixels that differ."""
    spots = [(x, y) for y in range(old.height) for x in range(old.width) if old.get(x, y) != new.get(x, y)]
    xs, ys = zip(*spots)
    return min(xs), min(ys), max(xs), max(ys)


def test_redraws():
    files = bmarc.load()
    new = gfx.redraw(files)
    for fid, data in new.items():
        old = bmlz.unpack(files[fid])
        start = gfx.Picture(old).start
        assert len(data) == len(old) and data[:start] == old[:start] and data != old, fid
    areas = {fid: changed(gfx.Picture(bmlz.unpack(files[fid])), gfx.Picture(data)) for fid, data in new.items()}
    for fid in gfx.NAMES:
        assert areas[fid][1] >= gfx.CELLS, f'{fid}: item art touched'
    left, top, right, bottom = areas[9994]
    assert left >= 240 and top >= 134 and bottom <= 143, 'logo touched'
