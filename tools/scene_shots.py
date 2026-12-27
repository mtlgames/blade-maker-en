"""Read through scenes of the current build: warp, press circle at every message, shoot before each press.

python -X utf8 tools/scene_shots.py SCENE [SCENE ...] [--presses 24] [--step 200] [--from 0]   -> work/qa/scenes/<scene>/

SCENE as in tools/debug/warp.lua. Each press comes --step frames after the last one (a full window types in ~100).
--from skips the shots of the first N presses.
"""
import argparse
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WARPED = 3000  # frames from power-on to the warped scene's first message, about


def shoot(scene, args):
    out = ROOT / 'work/qa/scenes' / scene
    for old in out.glob('f*.png'):
        old.unlink()
    keys = f'{args.step} -;' + f'6 circle;{args.step - 6} -;' * args.presses
    last = WARPED + args.step * (args.presses + 1)
    cmd = [sys.executable, '-X', 'utf8', 'tools/skill.py', 'emu.py', 'build/blade_maker_en.cue', '--out', str(out),
           '--debugger', '--frames', str(last), '--shots',
           ','.join(str(n) for n in range(WARPED + args.step * args.skip, last, args.step)),
           '--script', 'tools/debug/warp.lua', '--var', f"SCENE='{scene}'"]
    if args.presses:
        cmd += ['--var', f"WKEYS='{keys.rstrip(';')}'"]
    done = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, errors='replace')
    log = out / 'log.txt'
    bad = done.returncode or (log.is_file() and 'ASSERT' in log.read_text(errors='replace'))
    return f'{scene}: ' + (f'FAILED {done.stdout[-300:]}{done.stderr[-300:]}' if bad else
                           f'{len(list(out.glob("f*.png")))} shots')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('scenes', nargs='+')
    parser.add_argument('--presses', type=int, default=24)
    parser.add_argument('--step', type=int, default=200)
    parser.add_argument('--from', type=int, default=0, dest='skip')
    args = parser.parse_args()
    with ThreadPoolExecutor(3) as pool:
        lines = list(pool.map(lambda s: shoot(s, args), args.scenes))
    print('\n'.join(lines))
    sys.exit(any('FAILED' in line for line in lines))


if __name__ == '__main__':
    main()
