"""The menu part of the QA tour (phase 8): every menu, map, item page, item card, battle and lesson on both discs.

    python -X utf8 tools/menu_tour.py [GROUP ...] [--sheets]     default: every group; --sheets: no new runs

Runs go to work/qa/menus/{en,jp}/<job>/ and are kept while the disc, the Lua and the job are the same. Sheets:
work/qa/tour/menus/<group>_NN.png (2x) with the original's frame of the same number in work/qa/tour_jp/menus/. Only
frames that show something new get a tile. Exit 1 if a run failed.
"""
import argparse
import hashlib
import sys
from pathlib import Path

from PIL import Image

import tour

ROOT = tour.ROOT
RUNS = ROOT / 'work/qa/menus'
WARP = 'warp.lua'
CREDITS = 0x8F  # the op that rolls them
HOME = '300 -;6 circle;200 -;6 circle;200 -;6 triangle;100 -'
DOWN, UP, RIGHT, OK = ';6 down;30 -', ';6 up;30 -', ';6 right;30 -', ';6 circle'
FULL = ['COUNT=99', 'GOLD=59999']  # the screens read the low half of the gold; the assets then have seven digits
PAPER = (30, 15, 250, 215)  # the parchment of the stock screen
CARD = (118, 8, 214, 128)


def span(first, last, step=150):
    return list(range(first, last + 1, step))


def job(scene, shots, *variables, lua=(), keys=None, box=None):
    return {'scene': scene, 'shots': shots, 'vars': [*variables, *([f"WKEYS='{keys}'"] if keys else [])],
            'lua': [WARP, *lua], 'box': box}


def groups():
    down = [HOME + DOWN * n + OK for n in range(5)]
    out = {'title': {s: job(s, span(*r)) for s, r in {
        'title': (150, 3000), 'title_continue': (3000, 3600), 'title_option': (3000, 3600)}.items()}}
    out['home'] = {s: job(s, span(*r)) for s, r in {
        '1310_home_menu': (3300, 4200), '1310_shop_figures': (4100, 4400), '1310_system_menu': (4100, 4400),
        '1310_save': (4100, 4800), '1310_leave_menu': (3450, 3900), '1320_send_via2090': (3300, 5400),
        '1330_forge_category_via2090': (3300, 5200), '1330_forge_list_via2090': (5000, 5400),
        '1340_mix_menu_via2090': (3300, 5200)}.items()}
    out['home']['save_write'] = job('1310_save_write', span(4600, 8000, 200))
    out['home']['week'] = job('1310_week', [4900], 'WEEKLY=1', keys=down[3] + ';500 -')
    out['home']['month'] = job('1310', span(4100, 6500, 300), 'GOLD=59999', lua=['stress.lua'],
                               keys=down[3] + ';500 -' + ';6 circle;294 -' * 6)
    turns = ';6 down;294 -' * 7
    out['people'] = {
        'party': job('1310_party', span(4500, 6300, 300), 'LISTS=1', keys=HOME + ';6 circle;800 -' + turns),
        'customer': job('1310_customer', span(4500, 6300, 300), 'LISTS=1', keys=down[1] + ';800 -' + turns)}
    out['sale'] = {'2000_sale_menu': job('2000_sale_menu', span(10650, 11400)),
                   '2000_sale_recommend': job('2000_sale_recommend', span(11000, 11700, 100))}
    out['done'] = {
        '2090_done': job('2090_done', [3780, 4080], 'ORDER=1'),
        'bazaar': job('2530', [3830, 4380], 'BAZAAR=1', keys='550 -;6 circle;350 -;6 circle;300 -;6 circle;300 -'),
        '0.3': job('0.3', [4200]),
        'forge': job('1330_forge_detail_via2090', [5500, 5850, 8550],
                     keys='300 -;' + '6 circle;200 -;' * 10 + '4 up;23 -;' * 65 + '6 circle;500 -')}
    # a sale played on from each of its four commands (sell, haggle, suggest, refuse), and the smith's lesson
    out['lessons'] = {f'sale{n}': job(
        '9000_via2090', span(3900, 9900, 200), keys='900 -;' + '6 down;60 -;' * n + '6 circle;400 -'
        + ';6 circle;194 -' * 27) for n in range(4)}
    out['lessons']['9010'] = job('9010', span(3150, 6150, 200), 'LESSON=1', keys='500 -' + ';6 circle;194 -' * 14)
    # full shelves: ten categories, each list read to its end
    for name, values in (('full', FULL), ('one', ['COUNT=1', 'GOLD=0'])):
        shelf = {}
        for n in range(10):
            keys = HOME + DOWN * 2 + ';6 circle;200 -' + RIGHT * (n % 2) + DOWN * (n // 2) + ';6 circle;250 -'
            shelf[f'{name}{n}'] = job('1310', span(4500, 5700, 300) if name == 'full' else [4500], *values,
                                      lua=['stress.lua'], keys=keys + (';6 down;24 -' * 45), box=PAPER)
        shelf[f'{name}_figures'] = job('1310', span(4400, 5000, 300), *values, lua=['stress.lua'],
                                       keys=down[3] + ';900 -')
        for scene, at in (('1330_forge_list_via2090', 5400), ('1330_forge_detail_via2090', 5600),
                          ('1340_mix_menu_via2090', 5200), ('1320_send_via2090', 5400)):
            shelf[f'{name}_{scene}'] = job(scene, [at], *values, lua=['stress.lua'])
        out[name] = shelf
    out['maps'] = {'town': job('1300', span(3700, 4600), lua=['places.lua'])}
    for k in range(3):
        at = [(6 * k + n) % 15 for n in range(6)]
        put = 'VARS={' + ','.join(f'[{230 + n}]={v}' for n, v in enumerate(at)) + '}'
        out['maps'][f'region{k}'] = job('1300', span(3700, 5200, 300), put, lua=['vars.lua', 'region.lua'],
                                        keys='1100 -' + ';6 down;294 -' * 5)
    out['items'] = {f'item{n:02d}': job('1310', [4590], f'ITEM={n}', 'FROM=3980', lua=['item.lua'], box=PAPER,
                                        keys=HOME + DOWN * 2 + ';6 circle;200 -;6 circle;300 -;6 circle;500 -')
                    for n in range(6, 70)}
    # file 510 + 10 * kind holds 12 cards, the next one the rest
    out['cards'] = {f'card{kind}_{n:02d}': job(
        '3530', [3200], f'CARD={kind * 256 + n}', 'VIEW_SETTLE=1000000000', 'STAY=1', lua=['pages.lua', 'card.lua'],
        box=CARD) for kind, count in enumerate((33, 13, 19, 34)) for n in range(count)}
    # what comes between the scenes: the day's end, an ending's credits, the opening movie from a boot without input
    out['flow'] = {'800': job('800', span(3100, 4900)),
                   'credits': job('3560', span(3300, 9900, 220), lua=['jump.lua'],
                                  keys='450 -' + ';6 circle;60 -' * 5),
                   'movie': job('title', span(300, 7200, 300), 'NOBOOT=1', keys='7000 -')}
    out['flow']['credits']['jump'] = 13560
    # what the smith refuses: too little material, a full storeroom, more than 28 days
    page = ('300 -' + ';6 circle;200 -' * 3 + ';6 circle;100 -;6 circle;200 -' + ';6 circle;200 -' * 3
            + ';100 -')
    out['forge'] = {name: job(
        '1330_forge_detail_via2090', span(5400, 7600, 200), *values, lua=['stress.lua'],
        keys=page + ';4 up;12 -' * quantity + ';6 circle;300 -;6 circle;500 -') for name, quantity, *values in (
        ('no_material', 30, 'MATERIALS=2'), ('no_room', 60, 'COUNT=99'),
        ('too_long', 95, 'COUNT=0', 'MATERIALS=999'), ('order', 1))}
    battle = ['VIEW_SETTLE=1000000000', 'STAY=1']
    out['battle'] = {s: job(s, span(3200, 9000, 400), *battle, lua=['pages.lua']) for s in ('1200', '1210_via2090')}
    return out


def scripts(lang, spec):
    """The Lua of a run; the English one also logs the strings it draws (tools/text_cover.py)."""
    return [*spec['lua'], *(['textlog.lua'] if lang == 'en' else [])]


def digest(lang, spec):
    h = hashlib.sha1(repr(spec).encode())
    h.update(tour.DISCS[lang][0].with_suffix('.bin').read_bytes())
    for name in scripts(lang, spec):
        h.update((ROOT / 'tools/debug' / name).read_bytes())
    return h.hexdigest()


def run(lang, name, spec):
    out = RUNS / lang / name
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('*.png'):
        old.unlink()
    cmd = [sys.executable, '-X', 'utf8', str(Path(tour.SCRIPTS) / 'emu.py'), str(tour.DISCS[lang][0]), '--out',
           str(out), '--debugger', '--frames', str(spec['shots'][-1] + 10),
           '--shots', ','.join(map(str, spec['shots'])), '--var', f"SCENE='{spec['scene']}'"]
    for lua in scripts(lang, spec):
        cmd += ['--script', str(ROOT / 'tools/debug' / lua)]
    jump = [f'JUMP={x.at}' for x in tour.items(lang, spec['jump']) if x.op == CREDITS][-1:] if 'jump' in spec else []
    for value in [*spec['vars'], *jump]:
        cmd += ['--var', value]
    code = tour.run_cmd(cmd, out / 'emu.txt', 300)
    log = out / 'log.txt'
    if not code and log.exists() and 'ASSERT' in log.read_text(encoding='utf-8', errors='replace'):
        return 1
    return code


def capture(chosen):
    todo = {(lang, name): spec for jobs in chosen.values() for name, spec in jobs.items() for lang in ('en', 'jp')}
    done = tour.run_pool(list(todo), lambda n: run(*n, todo[n]), key=lambda n: digest(n[0], todo[n]),
                         marker=lambda n: RUNS / n[0] / n[1] / 'done')
    bad = [n for n, state in done.items() if state.startswith('FAIL')]
    print(f'menus: {len(done)} runs, {sum(s == "skipped" for s in done.values())} kept, {len(bad)} failed {bad}',
          flush=True)
    return bad


def tile(lang, name, frame, box):
    path = RUNS / lang / name / f'f{frame:06d}.png'
    if not path.exists():
        return Image.new('RGB', (640, 480) if not box else (2 * (box[2] - box[0]), 2 * (box[3] - box[1])))
    image = Image.open(path).convert('RGB')
    image = image.crop(box) if box else image
    return image.resize((image.width * 2, image.height * 2), Image.NEAREST)


def changed(a, b):
    """Whether two frames differ in more than a blinking cursor."""
    small = [im.convert('L').resize((160, 120)).tobytes() for im in (a, b)]
    return sum(abs(p - q) > 24 for p, q in zip(*small)) > 120


def sheets(group, jobs):
    en, jp = tour.QA / 'tour/menus', tour.QA / 'tour_jp/menus'
    for folder in (en, jp):
        for old in folder.glob(f'{group}_*.png'):
            old.unlink()
    pairs = []
    for name, spec in jobs.items():
        last = None
        for frame in spec['shots']:
            image = tile('en', name, frame, spec['box'])
            if last is None or changed(last, image):
                pairs.append((f'{name} f{frame}', image, tile('jp', name, frame, spec['box'])))
                last = image
    small = pairs[0][1].width < 300
    columns, size = (6, 24) if small else (3, 9)
    for n in range(0, len(pairs), size):
        part = pairs[n:n + size]
        for folder, which in ((en, 1), (jp, 2)):
            tour.sheet([(p[0], p[which]) for p in part], folder / f'{group}_{n // size:02d}.png', columns)
    print(f'{group}: {len(pairs)} frames')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('groups', nargs='*')
    parser.add_argument('--sheets', action='store_true', help='make the sheets again from the last runs')
    args = parser.parse_args()
    known = groups()
    unknown = [g for g in args.groups if g not in known]
    if unknown:
        parser.error(f'unknown group {unknown}; known: {" ".join(known)}')
    chosen = {g: known[g] for g in args.groups or known}
    if not args.sheets:
        tour.take_copy()
    bad = [] if args.sheets else capture(chosen)
    for group, jobs in chosen.items():
        sheets(group, jobs)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
