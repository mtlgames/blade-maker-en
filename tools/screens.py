"""What the player sees of each string, for the width gate (tools/boxes.py, docs/boxes.tsv).

python -X utf8 tools/screens.py    export the English as the build inserts it (speaker labels, wrapped rows, choice
                                   windows widened) to build/widths.tsv and fail on a box without a measurement or a
                                   line over its box

No emulator here: the one-command check and the lint run this from a clone.
"""
import re
import sys
from pathlib import Path

import boxes
import extract
import insert
import units

ROOT = Path(__file__).resolve().parents[1]


def visible(text, jp):
    """Cell input to boxes.py. D and H numbers use the game's full-width figures."""
    width = 0
    out = []
    parts = insert.CONTROL.split(text) if jp else re.split(r'\{([^{}]+)\}', text)
    for i, s in enumerate(parts):
        if i % 2 == 0:
            out.append(s)
        elif s == '@':
            out.append(r'\n')
        elif s.startswith('%'):
            width = int(s[-1])
        elif s.startswith('H'):
            out.append('９' * (width or 4))
        elif s.startswith('D'):
            out.append('９９')
        elif s.startswith('I'):
            out.append('W' * 16)
    return ''.join(out)


# Native tutorial calls to 0x80030E94, a3 in pairs, ordered by entry index starting at 10.
HELP = {
    'sales-help': (8, 14, 14, 8, 8, 8, 8, 16, 15, 14, 11, 7, 12),
    'forge-help': (9, 12, 11, 10, 13, 9, 13, 9, 9, 12, 10, 13),
}


def help_limits(parsed):
    """{id: letters per row} of the tutorial windows."""
    fields = insert.fields(parsed)
    out = {}
    for r in insert.records():
        kind = insert.group(r, *fields)
        if kind in HELP:
            fid, offset = r['id'].split(':')
            entry = parsed[int(fid)][1].index(int(offset, 16)) + 1
            out[r['id']] = 2 * HELP[kind][entry - 10]
    return out


def export(path):
    """Write one row per string (and box) to path and the tutorial windows' limits beside it."""
    parsed = extract.scripts(extract.sources()[0])
    fields = insert.fields(parsed)
    english = units.expand(insert.records(), lambda r: insert.group(r, *fields))
    rows = ['#id\tgroup\tjp\ten']
    limits = ['#id\tletters']
    helps = help_limits(parsed)
    wide = {}  # an option's string -> the width the build gives its window
    for fid, (_, _, items) in parsed.items():
        insert.widen(items, {int(k[6:], 16): insert.english(v) for k, v in english.items() if k.startswith(f'{fid}:')})
        for ask, options, _ in insert.choice_boxes(items):
            wide.update({f'{fid}:{at:04x}': int.from_bytes(ask.args[3][1], 'little') for at in options})
    for r in insert.records():
        kind = insert.group(r, *fields)
        if kind == 'assert':  # printf console, no screen box
            continue
        if kind.startswith('choice'):
            kind = f"choice{wide[r['id']]}"
        jp = visible(r['jp'], True)
        en = visible(english.get(r['id'], ''), False)
        if kind == 'detail':  # no breaks stored: units.expand pads each row, the game wraps every DETAIL letters
            en = r'\n'.join(en[i:i + units.DETAIL] for i in range(0, len(en), units.DETAIL))
        if kind in HELP:
            limit = helps[r['id']]
            limits.append(f"{r['id']}\t{limit}")
            if max([len(s) * 2 for s in jp.split(r'\n')] + [len(s) for s in en.split(r'\n')]) > limit:
                sys.exit(f"{r['id']}: exceeds {limit} letters in help window")
        if kind == 'speaker':
            jp, _, jp_body = jp.partition(r'\n')
            en, _, en_body = en.partition(r'\n')
            if jp_body or en_body:
                rows.append('\t'.join([r['id'] + '#2', 'dialogue', jp_body, en_body]))
        rows.append('\t'.join([r['id'], kind, jp, en]))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(rows) + '\n', encoding='utf-8')
    path.with_name('help-limits.tsv').write_text('\n'.join(limits) + '\n', encoding='utf-8')
    print(f'{len(rows)-1} player-facing fields exported')


def main():
    path = ROOT / 'build/widths.tsv'
    export(path)
    # the shots that prove a measurement are in work/ (not in git); tools/marker_check.py demands the files
    problems = boxes.problems(boxes.read_tsv(path, 4), boxes.read_tsv(ROOT / 'docs/boxes.tsv', 4), root=None)
    for line in problems:
        print(line)
    print(f'boxes: {len(problems)} problems')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
