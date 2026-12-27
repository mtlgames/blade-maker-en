"""Phase 6's gate: everything translated, reviewed and redrawn.

python -X utf8 tools/translate_check.py

- `batches.py lint`: every line has English that passes the text checks
- every batch's independent review is settled (work/review/verdicts: ok or fixed)
- every story chapter, written out anew from script/, has a current ok or fixed (work/qa/story/verdicts)
- every image listed under "To redraw" in docs/re/graphics.md is drawn by tools/gfx.py, and a fresh
  tools/build.py (build/stage) holds neither the Japanese one nor a bundle with a copy of it
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import bmarc
import gfx

ROOT = Path(__file__).resolve().parents[1]
STORY = 'work/qa/story'


def run(*args):
    done = subprocess.run([sys.executable, '-X', 'utf8', *args], cwd=ROOT, capture_output=True, encoding='utf-8',
                          errors='replace')
    return done.returncode, (done.stdout + done.stderr).strip()


def lint():
    return run('tools/batches.py', 'lint')


def reviews():
    return run('tools/skill.py', 'qa_gate.py', 'check', 'work/review/manifest.tsv', 'work/review/verdicts')


def story():
    for step in (('tools/batches.py', 'chapters'),
                 ('tools/skill.py', 'qa_gate.py', 'init', f'{STORY}/manifest.tsv', f'{STORY}/chapters', '--glob', '*.txt')):
        code, text = run(*step)
        if code:
            return code, text
    return run('tools/skill.py', 'qa_gate.py', 'check', f'{STORY}/manifest.tsv', f'{STORY}/verdicts')


def graphics():
    code, log = run('tools/build.py')  # build/stage may hold the marker disc of tools/marker_check.py
    if code:
        return code, log
    text = (ROOT / 'docs/re/graphics.md').read_text(encoding='utf-8')
    table = text.split('## To redraw')[1].split('\n## ')[0]
    rows = {int(n) for line in table.splitlines() if line.startswith('| ')
            for n in re.findall(r'\b\d{3,5}\b', line.split('|')[1])}
    problems = [f'{fid}: in the survey, not in tools/gfx.py' for fid in sorted(rows - set(gfx.DRAW))]
    problems += [f'{fid}: in tools/gfx.py, not in the survey' for fid in sorted(set(gfx.DRAW) - rows)]
    before, after = bmarc.load(), bmarc.load(ROOT / 'build/stage/tree/BM.BIN')
    new = gfx.patch(before)
    for fid, data in new.items():
        if after[fid] != data:
            problems.append(f'{fid}: the build does not hold the redrawn image')
        problems += [f'{fid}: Japanese copy left in {key}' for key, body in after.items() if before[fid] in body]
    return bool(problems) or not rows, '\n'.join(problems) or f'{len(rows)} images redrawn, no Japanese copy in the build'


def main():
    failed = False
    with ThreadPoolExecutor(4) as pool:
        jobs = [(f.__name__, pool.submit(f)) for f in (lint, reviews, story, graphics)]
        for name, job in jobs:
            code, text = job.result()
            print(f'== {name}: {"FAILED" if code else "ok"}\n{text[-3000:]}')
            failed |= bool(code)
    sys.exit(failed)


if __name__ == '__main__':
    main()
