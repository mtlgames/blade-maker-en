"""The QA tour (phase 8): every message of the script on screen, read back and laid out for the reviewers.

    python -X utf8 tools/tour.py run          play every scene and view the rest, check, make the sheets
    python -X utf8 tools/tour.py run --jp     the same scenes on the original disc, for the EN|JP frame sheets
    python -X utf8 tools/tour.py sheets       check and make the sheets again from the last runs

1. Every scene of tools/debug/scenes.tsv is entered from a cold boot and read to its end (tools/debug/pages.lua); one
   with choices is played again for the second and the third option.
2. The messages no scene showed (branches that need flags) go through the string viewer, in their own window type;
   every choice box is drawn once with its own instructions.
3. Every page is read back letter by letter (tools/readback.py) and compared with the text the build put on the disc.
   Exit 1 on any difference, or on a message that no run showed.
4. Sheets: work/qa/tour/text/ (each message once, at 2x, labelled with its id), work/qa/tour/frames/ (full frames of
   each scene) with twins from the original in work/qa/tour_jp/frames/; work/qa/tour/shown.txt has the ids drawn.

A run is kept while its disc, script and Lua are the same, so a killed tour goes on where it stopped.
"""
import argparse
import filecmp
import hashlib
import json
import re
import shutil
import struct
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path
from types import SimpleNamespace

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / 'tools/debug'))

import bmarc  # noqa: E402
import bmlz  # noqa: E402
import extract  # noqa: E402
import readback  # noqa: E402
import vm  # noqa: E402
from skill import SCRIPTS  # noqa: E402

sys.path.append(str(SCRIPTS))
from pool import run_cmd, run_pool  # noqa: E402

QA = ROOT / 'work/qa'
BUILT = [ROOT / 'build/blade_maker_en.bin', ROOT / 'build/blade_maker_en.cue', ROOT / 'build/stage/tree/BM.BIN']
COPY = QA / 'disc'  # the tours run on a copy: tools/check.py and the commit hook write build/ again
DISCS = {'en': (COPY / 'blade_maker_en.cue', COPY / 'BM.BIN'),
         'jp': (ROOT / 'rom/Blade Maker (Japan).cue', bmarc.BM)}
LUA = [ROOT / 'tools/debug' / name for name in ('warp.lua', 'pages.lua', 'textlog.lua')]
HOST = '2090'
CLEAR = 0x92
FRAMES = 60000
LIMIT = 0x5000  # bytes of a viewer block
# text on paper, on the strip, and the speaker names' colours; all exact on screen
INKS = {(65, 65, 65), (255, 255, 255), (0, 164, 82), (255, 0, 172), (16, 98, 255), (230, 49, 49)}


def copied():
    """Whether the tours' copy is the build on disk."""
    return all((COPY / p.name).is_file() and filecmp.cmp(p, COPY / p.name, shallow=False) for p in BUILT)


def take_copy():
    if not copied():
        COPY.mkdir(parents=True, exist_ok=True)
        for path in BUILT:
            shutil.copyfile(path, COPY / path.name)


@cache
def digest(lang):
    h = hashlib.sha1()
    for path in (DISCS[lang][0].with_suffix('.bin'), *LUA):
        h.update(path.read_bytes())
    return h.hexdigest()


@cache
def files(lang):
    return bmarc.load(DISCS[lang][1])


@cache
def items(lang, fid):
    return vm.disassemble(bmlz.unpack(files(lang)[fid]))[1]


@cache
def original(lang, fid):
    """{offset in this disc's script: offset in the original's, the one ids use}"""
    return {b.at: a.at for a, b in zip(items('jp', fid), items(lang, fid), strict=True)}


def emu(lang, out, *more, frames=FRAMES, lua=()):
    """Exit code of one run; its folder is emptied of the last run first."""
    out.mkdir(parents=True, exist_ok=True)
    for old in [*out.glob('*.png'), out / 'log.txt', out / 'done']:
        old.unlink(missing_ok=True)
    cmd = [sys.executable, '-X', 'utf8', str(Path(SCRIPTS) / 'emu.py'), str(DISCS[lang][0]), '--out', str(out),
           '--debugger', '--frames', str(frames), '--var', 'VIEW_SETTLE=1000000000', '--var', "WKEYS='1 -'"]
    for path in [*LUA, *lua]:
        cmd += ['--script', str(path)]
    for value in more:
        cmd += ['--var', value]
    return run_cmd(cmd, out / 'emu.txt', 300)


def jobs(todo, lang, run):
    done = run_pool(list(todo), run, key=lambda n: digest(lang) + todo[n][1], marker=lambda n: todo[n][0] / 'done')
    bad = [n for n, state in done.items() if state.startswith('FAIL')]
    print(f'{lang}: {len(done)} runs, {sum(s == "skipped" for s in done.values())} kept, {len(bad)} failed {bad}',
          flush=True)
    return bad


def scene_names():
    rows = (ROOT / 'tools/debug/scenes.tsv').read_text(encoding='utf-8').splitlines()
    names = [r.split('\t')[0] for r in rows if r and not r.startswith('#')]
    return [n for n in names if re.fullmatch(r'\d+(_via\d+)?', n)]


def scenes(lang):
    """Play every scene, then those with choices again for their other options. Returns the failed ones."""
    def last(scene):
        end = items(lang, 10000 + int(scene.split('_')[0]))[-1]
        return [f'LAST={end.at}'] if end.op == CLEAR else []

    def play(names):
        todo = {(s, pick): (QA / f'tour/run/{lang}/{s}.{pick}', '') for s, pick in names}
        return jobs(todo, lang, lambda n: emu(lang, todo[n][0], f"SCENE='{n[0]}'", f'PICK={n[1]}', 'STAY=1',
                                             'IDLE=2500', *last(n[0])))
    names = scene_names()
    bad = play([(s, 0) for s in names])
    asked = [s for s in names if list((QA / f'tour/run/{lang}/{s}.0').glob('c*.png'))]
    return bad + play([(s, pick) for s in asked for pick in (1, 2)])


# ---- what a run showed

class Page:
    def __init__(self, folder, name, box, message):
        self.shot, self.box, self.message = folder / f'p{name}.png', box, message
        self.number = int(name.rsplit('_', 1)[1])


def read_log(folder, lang, places=None):
    """(pages, [(script file, offset) of each string drawn]) of a run. places: {offset in the viewer's script:
    (script file, offset)}; without it the run played the game's own scripts."""
    pages, drawn = [], []
    for line in (folder / 'log.txt').read_text(encoding='utf-8', errors='replace').splitlines():
        word, _, rest = line.partition(' ')
        if word == 'TEXT':
            address = int(rest, 16)
            if address < 0x80000000:
                fid, at = address // 65536 + (0 if address // 65536 == 19990 else 10000), address % 65536
                if places and fid == 10000 + int(HOST):
                    fid, at = places.get(at - 3, (0, 0))
                    drawn.append((fid, at))
                else:
                    drawn += [(fid, at - 3), (fid, at)]  # after op 95 and its u16; a string read by entry
        elif word == 'PAGE':
            name, *box = rest.split()
            script, at, _ = name.split('_')
            fid, at = int(script) + 10000, int(at, 16)
            if places and fid == 10000 + int(HOST):
                if at not in places:
                    continue
                fid, at = places[at]
            pages.append(Page(folder, name, tuple(map(int, box)), (fid, at)))
    return pages, drawn


@cache
def messages(lang, fid):
    """{offset of its first string: (offsets, strings, operand, cleared after it, the message before on the page)}"""
    out, previous = {}, None
    code = items(lang, fid)
    ops = {x.at: (x, y) for x, y in zip(code, code[1:] + [None])}
    for show, group in vm.messages(code):
        if show is None:
            continue
        op, after = ops[show]
        first = group[0][0]
        clear = after is not None and after.op == CLEAR
        out[first] = ([at for at, _ in group], [text for _, text in group], op.args[0][1], clear, previous)
        previous = None if clear else first
    return out


def narrated(strings):
    return any(b'#30' in s for s in strings)


def text_rows(lang, message):
    """(rows of the box when the message is done, the number of the row the message starts on). The messages above it
    in the same box count: each starts a new row, or goes on with the last one if that ended in ;."""
    fid, at = message
    table = messages(lang, fid)
    chain = [at]
    while table[chain[0]][4] is not None:
        chain.insert(0, table[chain[0]][4])
    raw, start = [], 0
    cells = 20 if narrated(table[at][1]) else 15
    for n, one in enumerate(chain):
        if n and not re.search(rb'[;@](?:%00|#[0-9A-Fa-f]{2})*$', b''.join(raw)):
            raw.append(b'@')
        if one == at and raw:
            start = len(readback.expected(raw, cells)) - 1
        raw += [s for s in table[one][1] if s]
    return readback.expected(raw, cells), start


def check(pages):
    """[problem] of one message's pages: every row on screen must be a row of it (or of what stands above it in the
    same box), and every row of it must have been on screen."""
    allowed, start = text_rows('en', pages[0].message)
    allowed = [r.rstrip() for r in allowed]
    want = [r for r in allowed[start:] if r]
    out, seen = [], set()
    for page in pages:
        strip = page.box[1] > 100
        got = [r for r in readback.rows(page.shot, page.box, INKS) if r.strip(readback.FIGURE + ' ' if strip else '')]
        for row in got:
            match = [w for w in allowed if readback.same(w, row) or strip and w and readback.noisy(w, row)]
            if not match:
                out.append(f'{page.shot}: {row!r} is not in the message')
            seen.update(match)
    missing = [w for w in want if w not in seen]
    if missing:
        out.append(f'{pages[-1].shot}: not shown: {missing}')
    return out


def carried(message, best):
    """Whether a message that doesn't wait for the button was read on the pages of the one that goes on below it."""
    fid, at = message
    after = next((m for m in best if m[0] == fid and messages('en', fid)[m[1]][4] == at), None)
    if not after:
        return False
    got = [row for page in best[after] for row in readback.rows(page.shot, page.box, INKS)]
    rows, start = text_rows('en', message)
    return all(any(row.startswith(want.rstrip()) for row in got) for want in rows[start:])


def check_pieces(pages_of):
    """Problems of the joined messages, and their sheets. pages_of: {(fid, first string): [pages of each showing]}.
    The game starts a row with every string that prints something, so the rows must read like that on screen."""
    problems, tiles = [], []
    for fid, strings, _ in pieces():
        texts = [x.args[-1][1] for x in strings]
        rows = [r for t in texts for r in readback.expected([t], 15) if r.strip()]
        shown = [p for p in pages_of.get((fid, strings[0].at), []) if len(p.strings) == len(texts)
                 and p.strings == [x.at for x in strings]]
        name = f'{fid}:{original("en", fid)[strings[0].at]:04x}'
        if not shown:
            problems.append(f'{name}: joined message not shown')
            continue
        got = [row for page in shown[0].pages for row in readback.rows(page.shot, page.box, INKS) if row]
        problems += [f'{shown[0].pages[-1].shot}: joined message, not on screen: {want!r}'
                     for want in rows if not any(readback.same(want, row) for row in got)]
        problems += [f'{shown[0].pages[-1].shot}: joined message, unexpected: {row!r}'
                     for row in got if not any(readback.same(want, row) for want in rows)]
        tiles += [(f'{name} {p.number + 1}/{len(shown[0].pages)}', p) for p in covering(shown[0].pages)]
    for n in range(0, len(tiles), 36):
        sheet([(label, crop(p)) for label, p in tiles[n:n + 36]], QA / f'tour/text/pieces_{n // 36:02d}.png', 3)
    print(f'joined messages: {len(pieces())}, {len(tiles)} windows')
    return problems


def piece_pages():
    """{(fid, first string): [showing]} from the viewer runs; a showing has .strings, the offsets it was built from,
    and .pages."""
    out = {}
    for folder in view_folders():
        places = json.loads((folder / 'pieces.json').read_text(encoding='utf-8'))
        by_place = {place: (fid, ats) for place, fid, ats in places}
        shots = {}
        for line in (folder / 'log.txt').read_text(encoding='utf-8', errors='replace').splitlines():
            if line.startswith('PAGE '):
                name, *box = line.split()[1:]
                place = int(name.split('_')[1], 16)
                if place in by_place:
                    fid, ats = by_place[place]
                    shots.setdefault(place, []).append(Page(folder, name, tuple(map(int, box)), (fid, ats[0])))
        for place, pages in shots.items():
            fid, ats = by_place[place]
            out.setdefault((fid, ats[0]), []).append(SimpleNamespace(strings=ats, pages=pages))
    return out


def check_all(showings):
    """The problems of each showing of a message, up to the first without any."""
    out = []
    for pages in showings[:3]:
        out.append(check(pages))
        if not out[-1]:
            break
    return out


# ---- the string viewer

def assemble(blocks):
    """A script that shows messages (and choices) of the English disc one after the other.
    blocks: [('page', fid, first offset)] or [('choice', fid, [instructions])]. Returns (bytes, places, end)."""
    buf, places = bytearray(struct.pack('<H', 2)), {}
    window = None

    def raw(ins):
        buf.append(ins.op)
        for kind, value in ins.args:
            if kind in 'vrpx':
                buf.extend(value)
            elif kind == 's':
                buf.extend(struct.pack('<H', len(buf) + 2 + len(value)) + value)
            elif kind == 'j':
                buf.extend(struct.pack('<H', value))

    def op(code, *values):
        buf.extend(struct.pack('<B' + 'I' * len(values), code, *values))

    for at_block, (kind, fid, what) in enumerate(blocks):
        if kind == 'page':
            offsets, strings, operand, clear, _ = messages('en', fid)[what]
            narration = narrated(strings)
            if narration != window:
                window = narration
                if narration:
                    for ins in strip_setup():
                        raw(ins)
            for at, text in zip(offsets, strings):
                places[len(buf)] = (fid, at)
                buf.extend(struct.pack('<BH', 0x95, len(buf) + 3 + len(text)) + text)
            buf.extend(b'\x97' + operand)
            following = next((b[2] for b in blocks[at_block + 1:at_block + 2] if b[:2] == (kind, fid)), None)
            if clear or messages('en', fid).get(following, [None] * 5)[4] != what:  # the next one isn't in this box
                buf.append(CLEAR)
        elif kind == 'piece':
            window = False
            for ins in what[0]:
                places[len(buf)] = (fid, ins.at)
                raw(ins)
            raw(what[1])
            buf.append(CLEAR)
        else:
            if window is not False:
                window = False
            save, ask, options, choice = what
            op(0xD2, 1, 0xFFFFFFFF)
            raw(save)
            raw(ask)
            for ins in options:
                places[len(buf)] = (fid, ins.at)
                raw(ins)
            count = sum(k == 'j' for k, _ in choice.args)
            places[len(buf)] = (fid, choice.at)
            after = len(buf) + 1 + sum(4 for k, _ in choice.args if k in 'vr') + 2 * count
            raw(vm.Ins(choice.at, choice.op, [(k, after if k == 'j' else v) for k, v in choice.args]))
            buf.append(0x94)
            buf.append(0xEA)
            for _, value in save.args:
                buf.extend(value)
            op(0x93, 0)
    end = len(buf)
    op(0x97, 0)
    buf.extend(bytes([CLEAR]) * 16)
    return bytes(buf), places, end


def strip_setup():
    """The instructions of script 2020 that put its picture and the black strip up, before its first narration: from
    the one after the last cleared box. Its fade loop runs once. (Script 2000's also starts music, which hangs here.)"""
    code = items('en', 12020)
    first = next(at for at, m in messages('en', 12020).items() if narrated(m[1]))
    end = next(n for n, x in enumerate(code) if x.at == first)
    start = max(n for n, x in enumerate(code[:end]) if x.op == CLEAR) + 1
    return [x for x in code[start:end] if x.op != 0x6B]


def choices():
    """[(fid, (E9, 91, option strings, 96))] of every choice."""
    out = []
    for fid in sorted(files('en')):
        if fid not in extract.SCRIPTS:
            continue
        save = ask = None
        options = []
        for x in items('en', fid):
            if x.op == 0xE9:
                save = x
            elif x.op == 0x91:
                ask, options = x, []
            elif x.op == 0x95 and ask:
                options.append(x)
            elif x.op == 0x96 and ask and save:
                out.append((fid, (save, ask, options, x)))
                ask = None
    return out


GOTO, CALL, RETURN, STRING, CHOICE, DRAW = 0x64, 0x66, 0x68, 0x95, 0x96, 0x97


@cache
def pieces(lang='en'):
    """[(fid, instructions of its strings, drawing instruction)] of the messages the script puts together on the way:
    a random line in the middle, or an effect between two strings. Every way through the code from one cleared box to
    the next op 97 is followed; one is kept for each string that messages() doesn't have."""
    out = []
    for fid in sorted(files(lang)):
        if fid not in extract.SCRIPTS:
            continue
        code = items(lang, fid)
        index = {x.at: n for n, x in enumerate(code)}
        known = {at for m in messages(lang, fid).values() for at in m[0]}
        wanted = {x.at for x in code if x.op == STRING and x.at not in known}
        starts = [n + 1 for n, x in enumerate(code) if x.op in (CLEAR, RETURN)] if wanted else []
        todo = [(n, (), (), 0) for n in starts]
        while todo and wanted:
            n, strings, back, steps = todo.pop()
            if n >= len(code) or steps > 80:
                continue
            x = code[n]
            jumps = [index[v] for k, v in x.args if k == 'j' and v in index]
            if x.op == DRAW and not strings:  # nothing to draw yet
                todo.append((n + 1, strings, back, steps + 1))
            elif x.op == DRAW:
                new =wanted & {s.at for s in strings}
                if new:
                    wanted -= new
                    out.append((fid, strings, x))
            elif x.op == GOTO:
                todo += [(j, strings, back, steps + 1) for j in jumps]
            elif x.op == CALL:
                todo += [(j, strings, (*back, n + 1), steps + 1) for j in jumps]
            elif x.op == RETURN:
                todo += [(back[-1], strings, back[:-1], steps + 1)] if back else []
            elif x.op != CLEAR and x.op is not None:
                # a choice has its own window: the message starts anew after it
                more = (*strings, x) if x.op == STRING else () if x.op == CHOICE else strings
                todo += [(j, more, back, steps + 1) for j in (*jumps, n + 1)]
    return out


# The smiths' six orders at 0x8009B8D8 (item, count), which I0-I5 and D0-D5 of a text insert. Without an order the
# game looks a name up past its tables and hangs, so the viewer sets the longest names.
ORDERS = 'VARS={' + ','.join(f'[{16576 + 2 * n}]={item},[{16577 + 2 * n}]=99'
                             for n, item in enumerate((7, 63, 61, 41, 40, 33))) + '}'


def view(missing):
    """Show messages (their first offsets on the English disc) and every choice in the viewer. Returns the block
    folders and the failed ones."""
    plan, block, size, kind = [], [], 0, None
    units = []
    done = set()
    for fid, at in missing:
        chain = [at]
        while messages('en', fid)[chain[0]][4] is not None:  # a page starts at the first message in its box
            chain.insert(0, messages('en', fid)[chain[0]][4])
        table = list(messages('en', fid))
        while not messages('en', fid)[chain[-1]][3] and table.index(chain[-1]) + 1 < len(table):
            chain.append(table[table.index(chain[-1]) + 1])
        for one in chain:
            if (fid, one) not in done:
                done.add((fid, one))
                strings = messages('en', fid)[one][1]
                units.append((narrated(strings), ('page', fid, one), sum(len(s) + 3 for s in strings) + 6))
    units.sort(key=lambda u: u[0])
    units += [('piece', ('piece', fid, (strings, draw)), 400) for fid, strings, draw in pieces()]
    units += [('choice', ('choice', fid, what), 200) for fid, what in choices()]
    for group, unit, cost in units:
        if block and (group != kind or size + cost > LIMIT):
            plan.append(block)
            block, size = [], 0
        kind = group
        block.append(unit)
        size += cost
    if block:
        plan.append(block)
    todo, ends = {}, {}
    for n, block in enumerate(plan):
        data, places, end = assemble(block)
        folder = QA / f'tour/run/view/{n:02d}'
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'script.bin').write_bytes(data)
        (folder / 'shows.txt').write_text('0', encoding='ascii')
        joined, keys = [], iter(places)
        for _, fid, what in block if block[0][0] == 'piece' else ():  # a block holds one kind
            ats = [x.at for x in what[0]]
            joined.append(([next(keys) for _ in ats][0], fid, ats))
        (folder / 'pieces.json').write_text(json.dumps(joined), encoding='utf-8')
        (folder / 'places.json').write_text(json.dumps([[k, *v] for k, v in places.items()]), encoding='utf-8')
        todo[n] = (folder, hashlib.sha1(data).hexdigest() + str(end) + (ORDERS if n == 0 else ''))
        ends[n] = end
    bad = jobs(todo, 'en', lambda n: emu(
        'en', todo[n][0], f"SCENE='{HOST}'", f"VIEW='{(todo[n][0] / 'script.bin').as_posix()}'",
        f"SHOWS='{(todo[n][0] / 'shows.txt').as_posix()}'", f'STOP_AT={ends[n]}', 'IDLE=2500', ORDERS, frames=90000,
        lua=[ROOT / 'tools/debug/vars.lua']))
    (QA / 'tour/run/view/blocks.txt').write_text('\n'.join(str(f.name) for f, _ in todo.values()), encoding='ascii')
    return bad


def view_folders():
    index = QA / 'tour/run/view/blocks.txt'
    return [QA / 'tour/run/view' / n for n in index.read_text(encoding='ascii').split()] if index.exists() else []


def places_of(folder):
    path = folder / 'places.json'
    return {k: (fid, at) for k, fid, at in json.loads(path.read_text(encoding='utf-8'))} if path.exists() else None


def played(lang):
    """[(run folder, pages, strings drawn)] of the last scene runs."""
    out = []
    for name in scene_names():
        for pick in range(3):
            folder = QA / f'tour/run/{lang}/{name}.{pick}'
            if (folder / 'done').exists() and (folder / 'log.txt').exists():
                out.append((folder, *read_log(folder, lang)))
    return out


def all_messages():
    return [(fid, at) for fid in sorted(files('en')) if fid in extract.SCRIPTS for at in messages('en', fid)
            if any(r.strip() for r in readback.expected(messages('en', fid)[at][1], 20))]


def by_message(pages):
    """{message: its pages} of one run; a message shown twice keeps its last showing."""
    out = {}
    for page in pages:
        group = out.setdefault(page.message, [])
        if page.number == 0:
            group.clear()
        group.append(page)
    return out


# ---- sheets

def ident(message):
    fid, at = message
    return f'{fid}:{original("en", fid)[at]:04x}'


def covering(pages):
    """The fewest pages that show every row: a window scrolls one row per page."""
    keep = pages[::max(1, pages[0].box[3] // readback.ROW)]
    return keep if keep[-1] is pages[-1] else [*keep, pages[-1]]


def sheet(tiles, out, columns):
    """tiles: [(label, image)]"""
    wide = max(t.width for _, t in tiles) + 6
    high = max(t.height for _, t in tiles) + 16
    page = Image.new('RGB', (columns * wide, -(-len(tiles) // columns) * high), (40, 0, 60))
    draw = ImageDraw.Draw(page)
    for n, (label, tile) in enumerate(tiles):
        x, y = n % columns * wide, n // columns * high
        draw.text((x + 2, y + 1), label, fill=(255, 255, 0))
        page.paste(tile, (x, y + 13))
    out.parent.mkdir(parents=True, exist_ok=True)
    page.save(out)


def crop(page):
    x, y, w, h = page.box
    left, top = max(0, x - 22), max(0, y - 14)
    image = Image.open(page.shot).convert('RGB').crop((left, top, min(320, x + w + 24), min(240, y + h + 14)))
    return image.resize((image.width * 2, image.height * 2), Image.NEAREST)


def make_sheets(best):
    """best: {message: pages}. One sheet per 30 crops of a script; the same words are laid out once."""
    folder = QA / 'tour/text'
    for old in folder.glob('*.png') if folder.exists() else ():
        old.unlink()
    groups, seen = {}, set()
    for message in sorted(best):
        pages = best[message]
        words = tuple(messages('en', message[0])[message[1]][1])
        if words in seen:
            continue
        seen.add(words)
        chapter = message[0] // 100 * 100
        kind = 'strip' if pages[0].box[1] > 100 else 'paper'
        groups.setdefault((chapter, kind), []).extend(
            (f'{ident(message)} {p.number + 1}/{len(pages)}', p) for p in covering(pages))
    total = 0
    for (chapter, kind), tiles in groups.items():
        for n in range(0, len(tiles), 36):
            sheet([(label, crop(p)) for label, p in tiles[n:n + 36]], folder / f'{chapter}_{kind}_{n // 36:02d}.png', 3)
            total += 1
    print(f'text sheets: {total}, {sum(map(len, groups.values()))} windows')


def differs(a, b, limit=0.25):
    """Whether two frames differ in more than limit of their pixels outside the text."""
    small = [im.resize((32, 24)).tobytes() for im in (a, b)]
    return sum(abs(p - q) > 24 for p, q in zip(*small)) / len(small[0]) > limit


def make_frames():
    """Full frames of each scene where the picture changes, and the original's frame at the same message."""
    en, jp = QA / 'tour/frames', QA / 'tour_jp/frames'
    for folder in (en, jp):
        for old in folder.glob('*.png') if folder.exists() else ():
            old.unlink()
    twins = {}
    for folder, pages, _ in played('jp'):
        for page in pages:
            twins.setdefault((folder.name.split('.')[0], page.message), page.shot)
    shown, total = set(), 0
    for folder, pages, _ in played('en'):
        scene = folder.name.split('.')[0]
        tiles, last = [], None
        extra = [(p.name, p, None) for p in sorted(folder.glob('w*.png'))] + \
                [(p.name, p, None) for p in sorted(folder.glob('c*.png'))]
        first = [(ident(p.message), p.shot, p.message) for p in pages if p.number == 0]
        for label, shot, message in first + extra:
            if message in shown:
                continue
            image = Image.open(shot).convert('RGB')
            if message is None or last is None or differs(last, image):
                tiles.append((label, image, message))
                last = image
            if message:
                shown.add(message)
        # one column of three: the reviewer gets it beside the original's, and a wider pair is shrunk past reading
        for n in range(0, len(tiles), 3):
            part = tiles[n:n + 3]
            name = f'{folder.name}_{n // 3:02d}.png'
            sheet([(label, im) for label, im, _ in part], en / name, 1)
            pair = []
            for label, _, message in part:
                shot = message and twins.get((scene, (message[0], original('en', message[0])[message[1]])))
                pair.append((label if shot else label + ' (no twin)',
                             Image.open(shot).convert('RGB') if shot else Image.new('RGB', (320, 240))))
            sheet(pair, jp / name, 1)
            total += 1
    print(f'frame sheets: {total}')


def choice_sheets():
    folder = QA / 'tour/choices'
    for old in folder.glob('*.png') if folder.exists() else ():
        old.unlink()
    tiles = []
    rows = {(fid, choice.at): int.from_bytes(ask.args[2][1][:2], 'little') for fid, (_, ask, _, choice) in choices()}
    for block in view_folders():
        places = places_of(block)
        for shot in sorted(block.glob(f'c{HOST}_*.png')):
            where = places.get(int(shot.stem.split('_')[1], 16))
            if where:
                top = min(max(rows[where] - 26, 0), 140)
                image = Image.open(shot).convert('RGB').crop((30, top, 310, top + 100))
                tiles.append((f'{where[0]}:{original("en", where[0])[where[1]]:04x}', image.resize((560, 200))))
    for n in range(0, len(tiles), 18):
        sheet(tiles[n:n + 18], folder / f'choices_{n // 18:02d}.png', 3)
    want = len(choices())
    print(f'choices: {len(tiles)} of {want}')
    return [] if len(tiles) == want else [f'{want - len(tiles)} choices not shown']


def report():
    """Check every page of the last runs and make the sheets. Returns the problems."""
    problems, best, drawn = [], {}, set()
    folders = played('en') + [(f, *read_log(f, 'en', places_of(f))) for f in view_folders()]
    texts = {}
    for folder, pages, strings in folders:
        drawn.update(strings)
        for message, group in by_message(pages).items():
            texts.setdefault(message, []).append(group)
    texts = {m: groups for m, groups in texts.items() if m[1] in messages('en', m[0])}
    with ProcessPoolExecutor(8) as pool:
        for (message, showings), found in zip(texts.items(), pool.map(check_all, texts.values(), chunksize=40)):
            if [] in found:
                best[message] = showings[found.index([])]
            else:
                problems += found[0]
    missing = [m for m in all_messages() if m not in best and m not in texts and not carried(m, best)]
    problems += [f'{ident(m)}: no run showed it' for m in missing]
    ids = {f'{fid}:{original("en", fid)[at]:04x}' for fid, at in drawn if fid in extract.SCRIPTS
           and at in original('en', fid)}
    (QA / 'tour/shown.txt').write_text('\n'.join(sorted(ids)) + '\n', encoding='utf-8')
    make_sheets(best)
    problems += check_pieces(piece_pages())
    make_frames()
    problems += choice_sheets()
    print(f'{len(best)} of {len(all_messages())} messages read back in full')
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=['run', 'sheets'])
    parser.add_argument('--jp', action='store_true', help='play the original disc')
    args = parser.parse_args()
    failed = []
    if args.jp:
        return 1 if scenes('jp') else 0
    if args.command == 'run':
        take_copy()
        failed += scenes('en')
        shown = {p.message for _, pages, _ in played('en') for p in pages}
        failed += view([m for m in all_messages() if m not in shown])
    problems = [f'run failed: {n}' for n in failed] + report()
    (QA / 'tour/problems.txt').write_text('\n'.join(problems) + '\n', encoding='utf-8')
    print('\n'.join(problems[:40]))
    print(f'tour: {len(problems)} problems (work/qa/tour/problems.txt)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
