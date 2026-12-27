"""The debug tool's check (phase 2): python -X utf8 tools/debug/check.py

1. a save the game writes itself on a blank card, then edited (gold);
2. every scene of scenes.tsv from a cold boot, with a state and a proof shot (scene_states.py, --resume: scenes
   already proven with the same disc, warp.lua and row are skipped), and the edited save loaded from the title;
3. the string viewer on one script.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
sys.path.insert(0, str(ROOT / 'tools/debug'))

import card  # noqa: E402
from skill import SKILL  # noqa: E402

DISC = 'rom/Blade Maker (Japan).cue'
SAVES = ROOT / 'work/saves'
GOLD = 9999999
GOLD_ADDR = 0x80093790  # the loaded game's gold
LOAD_ROUTE = ('1500 -;6 start;400 -;6 start;400 -;6 start;200 -;6 down;60 -;6 circle;300 -;6 circle;400 -;'
              '6 circle;1200 -')


def run(*args):
    print('>', ' '.join(str(a) for a in args[:3]), flush=True)
    subprocess.run([sys.executable, '-X', 'utf8', *map(str, args)], check=True, cwd=ROOT)


def make_saves():
    SAVES.mkdir(parents=True, exist_ok=True)
    day1, edited = SAVES / 'day1.mcd', SAVES / 'edit_gold.mcd'
    if not day1.exists():
        blank, out = SAVES / 'blank.mcd', ROOT / 'work/qa/save_write'
        blank.write_bytes(card.blank())
        run(Path(SKILL) / 'scripts/emu.py', DISC, '--out', out, '--debugger', '--frames', 12000, '--sav', blank,
            '--script', 'tools/debug/warp.lua', '--var', "SCENE='1310_save_write'")
        written = out / 'memcard1.mcd'
        if b'BISLPS-01795' not in written.read_bytes()[:16 * 128]:
            sys.exit('check.py: the game wrote no save (work/qa/save_write)')
        shutil.copy(written, day1)
    edited.write_bytes(card.set_money(day1.read_bytes(), GOLD))


def main():
    make_saves()
    run(Path(SKILL) / 'scripts/scene_states.py', 'regen', 'tools/debug/scenes.tsv', '--rom', DISC,
        '--warp', 'tools/debug/warp.lua', '--out', 'work/states', '--jobs', 6, '--frames', 4200, '--debugger',
        '--resume', '--sav-cases', 'work/saves/edit_*.mcd', '--sav-route', LOAD_ROUTE,
        '--sav-flag', f'0x{GOLD_ADDR:08X}=0x{GOLD & 0xFF:02X}')
    run('tools/debug/view.py', '11310')
    print('debug tool: ok')


if __name__ == '__main__':
    main()
