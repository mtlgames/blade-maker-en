"""Text coverage (phase 8): every string of script/ was drawn in a run of the QA tour, or has a reason why it can't be.

    python -X utf8 tools/text_cover.py

Reads the logs of tools/tour.py (scenes and string viewer) and tools/menu_tour.py on the English disc, turns their
addresses into ids and hands both to the skill's textcover.py: work/qa/cover/log.txt, build/strings.tsv. The address
written there is the id's own (file * 0x10000 + offset on the original disc, or the RAM address), so it doesn't move.
docs/text_unshown.tsv holds the accepted ones, "id<TAB>reason". A reason that starts with "copy of ID" is checked: the
string ID must have the same Japanese and English and have been drawn. Exit 1 if a string is neither shown nor listed.
"""
import json
import re
import subprocess
import sys

import extract
import menu_tour
import tour

COVER = tour.QA / 'cover'
STRINGS = tour.ROOT / 'build/strings.tsv'
WAIVED = tour.ROOT / 'docs/text_unshown.tsv'


def number(key):
    fid, address = key.split(':')
    return int(address, 16) if fid == 'exe' or int(address, 16) >= 0x80000000 else int(fid) << 16 | int(address, 16)


def drawn():
    """Numbers of the strings the runs drew."""
    logs = [strings for _, _, strings in tour.played('en')]
    logs += [tour.read_log(f, 'en', tour.places_of(f))[1] for f in tour.view_folders()]
    out = set()
    for folder in sorted((menu_tour.RUNS / 'en').glob('*/')):
        if (folder / 'done').exists():
            logs.append(tour.read_log(folder, 'en')[1])
            out.update(int(line[5:], 16) for line in (folder / 'log.txt').read_text(errors='replace').splitlines()
                       if line.startswith('TEXT 8') and len(line) == 13)
    for strings in logs:
        for fid, at in strings:
            if fid in extract.SCRIPTS and at in tour.original('en', fid):
                out.add(fid << 16 | tour.original('en', fid)[at])
    return out


def main():
    texts = {r['id']: (r['jp'], r['en']) for path in sorted((tour.ROOT / 'script').glob('*.json'))
             for r in json.loads(path.read_text(encoding='utf-8'))}
    STRINGS.write_text(''.join(f'{i}\t{number(i):x}\n' for i in texts), encoding='utf-8')
    COVER.mkdir(parents=True, exist_ok=True)
    shown = drawn()
    (COVER / 'log.txt').write_text(''.join(f'TEXT {n:x}\n' for n in sorted(shown)), encoding='utf-8')
    wrong = 0
    for line in WAIVED.read_text(encoding='utf-8').splitlines()[1:]:
        key, reason = line.split('\t')
        copy = re.match(r'copy of ([\w:]+)', reason)
        if copy and (texts[key] != texts[copy[1]] or number(copy[1]) not in shown):
            print(f'{key}: {copy[1]} is another text, or was not drawn')
            wrong += 1
    code = subprocess.run([sys.executable, '-X', 'utf8', f'{tour.SCRIPTS}/textcover.py', str(COVER), str(STRINGS),
                           '--waive', str(WAIVED)]).returncode
    return code or min(wrong, 1)


if __name__ == '__main__':
    sys.exit(main())
