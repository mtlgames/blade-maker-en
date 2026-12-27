"""Setup invariants: the dump listing is real, and a wrong dump is refused."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "tools"))
import check_rom


def test_rom_sha1_lists_the_disc():
    rows = [l.split(None, 1) for l in (ROOT / "rom.sha1").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]
    assert rows == [["0db9a1f6720c48476866a830e754e1ee2b61b581", "rom/Blade Maker (Japan).bin"]]


def test_wrong_dump_is_refused(tmp_path):
    listing = tmp_path / "rom.sha1"
    listing.write_text("0" * 40 + "  tests/test_setup.py\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="expected 0000"):
        check_rom.check(listing)
