"""Turn the reviewers' reports into the verdicts of phase 6's gate. Nothing here passes a text by hand.

python -X utf8 tools/settle.py minors          file every Minor finding in docs/polish.md; tick the ones whose line changed
python -X utf8 tools/settle.py waive FILE.tsv  tick open Minor findings: first id<TAB>reason
python -X utf8 tools/settle.py batch [--check] every work/review/reports/bNNN.md
python -X utf8 tools/settle.py story [--check] every chapter of work/qa/story, written out anew from script/

batch  A finding counts as settled when each line it names reads differently than in the reviewed pairs file, or
       docs/review-rejected.tsv gives the reason it was turned down. Any other Critical or Important stops the run.
story  The verdict is the reviewer's own, and only from a report on today's chapter (the digest of tools/reviews.py).
       After an edit: tools/reviews.py story. A finding that is wrong: docs/review-rejected.tsv, then review again.
minors A Minor whose line stayed is left open: edit the English, or waive it with a reason.
       Lines already in docs/polish.md keep their decision.
--check writes no docs/polish.md: it fails when a Minor finding is missing there.
"""
import re
import subprocess
import sys
from pathlib import Path

import batches
import reviews

ROOT = Path(__file__).resolve().parents[1]
POLISH = ROOT / 'docs/polish.md'
BASE = {'batch': ROOT / 'work/review', 'story': ROOT / 'work/qa/story'}
TEXTS = {'batch': '.', 'story': 'chapters'}
ID = re.compile(r'\b\d{4,5}:[0-9a-f]{4,8}\b')


def gate(*args):
    subprocess.run([sys.executable, '-X', 'utf8', 'tools/skill.py', 'qa_gate.py', *map(str, args)], cwd=ROOT, check=True,
                   stdout=subprocess.DEVNULL)


def findings(report):
    """[(level, finding)] of a report, worded as qa_gate.py files them."""
    out, level, first = [], '', False
    for line in report.splitlines():
        if head := re.match(r'#{2,4}\s*(\w+)', line):
            level, first = head[1].lower(), True
        elif level in ('critical', 'important', 'minor') and line.strip():
            item = re.sub(r'^\s*(?:[-*]|\d+[.)])\s*', '', line).strip()
            if first and re.match(r'(?i)[\W_]*none\b(?! of\b| but\b)', item):
                level = ''
            else:
                out.append((level, item))
            first = False
    return out


def flagged(finding):
    """The lines a finding is about: the ids before its first dash, else the first one it names."""
    return list(dict.fromkeys(ID.findall(re.split(r' [-–—] ', finding)[0]) or ID.findall(finding)[:1]))


def reviewed(kind, report):
    """{id: digest of the English the reviewer saw}."""
    if kind == 'batch':
        return dict(batches.read_tsv(BASE[kind] / f'{report.stem}.txt.hashes'))
    lines = report.with_suffix('.txt').read_text(encoding='utf-8').split('\n')
    return {a[3:].split(' | ')[0]: batches.digest(b.strip()) for a, b in zip(lines, lines[1:]) if a.startswith('>> ')}


def changed(finding, saw, now):
    """Every line the finding names reads differently now."""
    ids = [i for i in flagged(finding) if i in saw]
    return bool(ids) and all(batches.digest(now[i]) != saw[i] for i in ids)


def english():
    return {i: e.get('en') or '' for i, e in batches.index().items()}


def file_minors(polish, name, found, saw, now):
    """docs/polish.md with the Minor findings of one report; decisions already there stay."""
    lines = polish.rstrip('\n').split('\n')
    for level, finding in found:
        if level != 'minor' or f'- [x] {finding}' in lines:
            continue
        done = changed(finding, saw, now)
        entry = [f'- [{"x" if done else " "}] {finding}', f'  {"fixed" if done else "open"} ({name})']
        if f'- [ ] {finding}' in lines:
            at = lines.index(f'- [ ] {finding}')
            if done:
                lines[at:at + 2] = entry
        else:
            lines += entry
    return '\n'.join(lines) + '\n'


def minors(kinds=('batch', 'story')):
    now, polish = english(), POLISH.read_text(encoding='utf-8')
    for kind in kinds:
        for report in sorted((BASE[kind] / 'reports').glob('*.md')):
            if report.with_suffix('.sha1').is_file() and (kind == 'batch' or report.with_suffix('.txt').is_file()):
                polish = file_minors(polish, report.stem, findings(report.read_text(encoding='utf-8')),
                                     reviewed(kind, report), now)
    POLISH.write_text(polish, encoding='utf-8', newline='\n')
    left = polish.count('\n- [ ] ')
    print(f'{POLISH.name}: {polish.count(chr(10) + "- [x] ")} settled, {left} open')
    return left


def waive(rows):
    """Tick open Minor findings by hand, each with its reason."""
    lines = POLISH.read_text(encoding='utf-8').rstrip('\n').split('\n')
    for key, why in rows:
        hits = [n for n, line in enumerate(lines) if line.startswith('- [ ] ') and flagged(line)[:1] == [key]]
        if not hits or not why.strip():
            sys.exit(f'{key}: no open finding starts with it, or no reason given')
        for n in hits:
            lines[n] = '- [x] ' + lines[n].removeprefix('- [ ] ')
            lines[n + 1] = f'  waived: {why}'
    POLISH.write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')


def problems(kind):
    """What keeps the reports of a kind from being turned into verdicts."""
    out, now, turned_down = [], english(), reviews.rejected()
    filed = set(POLISH.read_text(encoding='utf-8').split('\n'))
    for text in sorted((BASE[kind] / TEXTS[kind]).glob('*.txt')):
        report = BASE[kind] / 'reports' / f'{text.stem}.md'
        if not report.with_suffix('.sha1').is_file():
            out.append(f'{text.stem}: no finished report')
            continue
        if kind == 'story' and not reviews.current(kind, text):
            out.append(f'{text.stem}: changed since its review: python -X utf8 tools/reviews.py story {text.stem}')
            continue
        for level, finding in findings(report.read_text(encoding='utf-8')):
            if level == 'minor':
                if not {f'- [x] {finding}', f'- [ ] {finding}'} & filed:
                    out.append(f'{text.stem}: not in {POLISH.name}: {finding}')
            elif kind == 'batch' and not changed(finding, reviewed(kind, report), now) and not all(
                    i in turned_down for i in flagged(finding) or ['']):
                out.append(f'{text.stem}: {level}, line unchanged and no reason given: {finding}')
    return out


def settle(kind):
    if kind == 'story':
        reviews.chapters()
    if bad := problems(kind):
        sys.exit('\n'.join(bad))
    base, tally = BASE[kind], {}
    gate('init', base / 'manifest.tsv', base / TEXTS[kind], '--glob', '*.txt')
    (base / 'verdicts').mkdir(exist_ok=True)
    for text in sorted((base / TEXTS[kind]).glob('*.txt')):
        out = base / 'verdicts' / f'{text.stem}.tsv'
        gate('verdict', base / 'reports' / f'{text.stem}.md', out)
        said = out.read_text(encoding='utf-8').rstrip('\n').split('\n')[-1].split('\t')[1]
        if kind == 'batch' and said != 'ok':
            said = 'fixed'
            with open(out, 'a', encoding='utf-8', newline='\n') as f:
                f.write(f'{text.stem}\tfixed\tevery finding changed its line or is in docs/review-rejected.tsv\n')
        tally[said] = tally.get(said, 0) + 1
    print(f'{kind}: ' + ', '.join(f'{n} {said}' for said, n in sorted(tally.items())))


def main(args):
    check = '--check' in args
    args = [a for a in args if a != '--check']
    if args == ['minors']:
        minors()
    elif len(args) == 2 and args[0] == 'waive':
        waive([line.split('\t', 1) for line in Path(args[1]).read_text(encoding='utf-8').splitlines() if line.strip()])
        minors()
    elif len(args) == 1 and args[0] in BASE:
        if not check:
            minors(args)
        settle(args[0])
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
