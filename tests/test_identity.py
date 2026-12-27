"""Unpack and repack with no edits gives the original disc (skipped on a clone without the dump and tools)."""
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import bmarc  # noqa: E402
import build  # noqa: E402

TOOLS = any((build.ROOT / 'tools/mkpsxiso').glob('*/mkpsxiso*'))


@pytest.mark.skipif(not (build.CUE.with_suffix('.bin').is_file() and TOOLS), reason='no dump or no mkpsxiso')
def test_identity_disc(tmp_path):
    build.identity(tmp_path)


@pytest.mark.skipif(not bmarc.BM.exists(), reason='no unpacked disc')
def test_archive_replaces_only_the_named_file():
    data = bmarc.BM.read_bytes()
    before = {fid: data[off:off + size] for fid, off, size in bmarc.entries(data)}
    new = bytes(range(256)) * 20  # longer than the original, so every later file moves
    out = build.archive(data, {10000: new})
    after = {fid: out[off:off + size] for fid, off, size in bmarc.entries(out)}
    assert list(after) == list(before)
    assert after.pop(10000) == new
    before.pop(10000)
    assert after == before
    assert len(out) % 2048 == 0
