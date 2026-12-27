"""Replay width probes in the game's own windows on the marker build."""
import concurrent.futures
import hashlib
import struct
import subprocess
import sys
from pathlib import Path

from letters import encode
from skill import SCRIPTS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'work/qa/shots/width'


def fixture():
    buf = bytearray(b'\x02\x00')
    shows = {}

    def op(code, *args):
        buf.extend(struct.pack('<B' + 'I' * len(args), code, *args))

    def text(value):
        buf.extend(struct.pack('<BH', 0x95, len(buf) + 3 + len(value)) + value)

    def page(name, lines):
        for line in lines:
            text(b'#10')
            text(line)
        shows[name] = len(buf)
        op(0x97, 3)
        op(0x92)

    printable = ''.join(map(chr, range(32, 127))) + '  end'
    page('ascii1', [encode(printable[i:i + 30]) for i in range(0, 90, 30)])
    page('ascii2', [encode(printable[90:]), encode('Odd') + b'#70' + encode('! Maim Ww'),
                    encode('The quick brown fox jumps 123')])
    page('scroll', [encode(f'[{i}] The quick brown fox jumps!') for i in range(6)])
    # Close normal dialogue, then use the same ops as the prologue choice.
    op(0xd2, 1, 0xffffffff)
    for w in range(64, 193, 16):
        box = 64, 36, w, 32
        op(0xe9, *box)
        op(0x91, 1, *box, 0, 2)
        for idx in range(2):
            text(b'#E0')
            text((b'!0' if not idx else b'') + encode((f'[{w:03}] ' + 'abcdefghijklmnopqr')[:w // 8]))
        shows[f'choice{w}'] = len(buf)
        op(0x96, 64, 36, 2, 0)
        target = len(buf) + 4
        buf.extend(struct.pack('<HH', target, target))
        op(0x94)
        op(0xea, *box)
        op(0x93, 0)
    return buf, shows


def run():
    OUT.mkdir(exist_ok=True, parents=True)
    data, shows = fixture()
    (OUT / 'probe.bin').write_bytes(data)
    (OUT / 'shows.txt').write_text(' '.join(map(str, shows.values())), encoding='ascii')
    for n in range(len(shows)):
        (OUT / f'v{n:04d}.png').unlink(missing_ok=True)
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(SCRIPTS) / 'emu.py'), 'build/blade_maker_en.cue',
                    '--out', str(OUT), '--debugger', '--frames', '11000', '--smoke',
                    '--script', 'tools/debug/warp.lua', '--script', 'tools/debug/type.lua',
                    '--var', "SCENE='2000'", '--var', 'VIEW_SETTLE=240',
                    '--var', f"VIEW='{OUT.as_posix()}/probe.bin'", '--var', f"SHOWS='{OUT.as_posix()}/shows.txt'"],
                   check=True, cwd=ROOT)
    for n, name in enumerate(shows):
        shot = OUT / f'v{n:04d}.png'
        if not shot.exists():
            sys.exit(f'missing {name}')
        shot.replace(OUT / f'{name}.png')
    if 'ASSERT' in (OUT / 'log.txt').read_text():
        sys.exit('in-game assertion')


HOME = '300 -;6 circle;200 -;6 circle;200 -;6 triangle;100 -;'
DOWN = '6 down;30 -;'
JOBS = {
    # scene: frames to retain, additional --var assignments
    '2000': ([3100, 4000], "WKEYS='350 -;6 circle;300 -;6 circle;1000 -'"),
    'title_option': ([3600],),
    '1310_save': ([3600, 3870, 4050, 4600],),
    '1310_leave_menu': ([3900],),
    '1310_stock_list': ([3780, 3960, 4590], f"WKEYS='{HOME}{DOWN*2}6 circle;200 -;6 circle;300 -;6 circle;500 -'"),
    '1310_party': ([3600, 4200], 'LISTS=1', f"WKEYS='{HOME}6 circle;500 -'"),
    '1310_customer': ([4200], 'LISTS=1', f"WKEYS='{HOME}{DOWN}6 circle;500 -'"),
    '1310_week': ([4900], 'WEEKLY=1', f"WKEYS='{HOME}{DOWN*3}6 circle;500 -'"),
    '2090_done': ([3780], 'ORDER=1'),
    '1300': ([4150], "WKEYS='750 -;6 down;250 -;6 down;300 -'"),
    '0.3': ([4200],),
    '2530': ([3830, 4380], 'BAZAAR=1', "WKEYS='550 -;6 circle;350 -;6 circle;300 -;6 circle;300 -'"),
    '9010': ([3150, 3390, 3600], 'LESSON=1', "WKEYS='500 -;6 circle;230 -;6 circle;230 -'"),
    '1330_forge_detail_via2090': ([5500, 5850, 8550],
        "WKEYS='300 -;" + '6 circle;200 -;' * 10 + '4 up;23 -;' * 65 + "6 circle;500 -'"),
    '9000_via2090': ([4050, 5130], "WKEYS='900 -;6 down;120 -;6 circle;400 -;6 circle;340 -'"),
    '2000_sale_menu': ([10710, 10980, 11400],),
}


def capture(scene):
    frames, *variables = JOBS[scene]
    dest = OUT / scene
    shots = [dest / f'f{n:06d}.png' for n in frames]
    for path in shots:
        path.unlink(missing_ok=True)
    cmd = [sys.executable, '-X', 'utf8', str(Path(SCRIPTS) / 'emu.py'), 'build/blade_maker_en.cue',
           '--out', str(dest), '--debugger', '--frames', str(frames[-1]), '--smoke',
           '--shots', ','.join(map(str, frames)), '--script', 'tools/debug/warp.lua',
           '--script', 'tools/debug/type.lua', '--var', f"SCENE='{scene}'"]
    for value in variables:
        cmd.extend(['--var', value])
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, errors='replace')
    if result.returncode or not all(path.is_file() for path in shots):
        raise RuntimeError(f'{scene}: {result.stdout} {result.stderr}')
    if 'ASSERT' in (dest / 'log.txt').read_text():
        raise RuntimeError(f'{scene}: in-game assertion')
    print(f'{scene}: {len(shots)} shots', flush=True)


def tour():
    # Reuse proofs only for byte-identical disc and probes. emu.py owns the shared slot limit.
    digest = hashlib.sha256()
    for path in (ROOT / 'build/blade_maker_en.bin', Path(__file__), ROOT / 'tools/debug/warp.lua',
                 ROOT / 'tools/debug/type.lua'):
        digest.update(path.read_bytes())
    stamp = OUT / 'tour.sha256'
    missing = [s for s, (frames, *_) in JOBS.items()
               if any(not (OUT / s / f'f{n:06d}.png').is_file() for n in frames)]
    if not stamp.exists() or stamp.read_text() != digest.hexdigest():
        missing = list(JOBS)
    if missing:
        stamp.unlink(missing_ok=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(capture, missing))
        stamp.write_text(digest.hexdigest())


if __name__ == '__main__':
    run()
