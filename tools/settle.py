"""Record settled reviews in the gates of phase 6: the reviewer's own verdict, then "fixed" where it was "issue".

python -X utf8 tools/settle.py batch "note"          every work/review/reports/bNNN.md
python -X utf8 tools/settle.py story "note" [NAME..] every chapter (or these) of work/qa/story

Run it only after the findings are merged into script/ (docs/fix-brief.md): an edit made later makes a story
verdict stale. A report without its .sha1 stamp (tools/reviews.py) is unfinished and stops the run.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KINDS = {'batch': (ROOT / 'work/review', '.', ROOT / 'work/review/manifest.tsv'),
         'story': (ROOT / 'work/qa/story', 'chapters', ROOT / 'work/qa/story/manifest.tsv')}


def gate(*args):
    subprocess.run([sys.executable, '-X', 'utf8', 'tools/skill.py', 'qa_gate.py', *map(str, args)], cwd=ROOT, check=True,
                   stdout=subprocess.DEVNULL)


def main(kind, note, *names):
    base, texts, manifest = KINDS[kind]
    reports = {p.stem: p for p in sorted((base / 'reports').glob('*.md'))}
    unfinished = [n for n, p in reports.items() if not p.with_suffix('.sha1').exists()]
    missing = [p.stem for p in (base / texts).glob('*.txt') if p.stem not in reports]
    if unfinished or missing:
        sys.exit(f'unfinished: {unfinished}  no report: {missing}')
    if kind == 'story':
        subprocess.run([sys.executable, '-X', 'utf8', 'tools/batches.py', 'chapters'], cwd=ROOT, check=True)
    gate('init', manifest, base / texts, '--glob', '*.txt')
    (base / 'verdicts').mkdir(exist_ok=True)
    settled = 0
    for name in names or reports:
        out = base / 'verdicts' / f'{name}.tsv'
        gate('verdict', reports[name], out)
        lines = out.read_text(encoding='utf-8').rstrip('\n').split('\n')
        if lines[-1].split('\t')[1] != 'ok':
            settled += 1
        lines.append(f'{name}\tfixed\t{note}')
        out.write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    print(f'{len(names or reports)} verdicts, {settled} with issues now settled')


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in KINDS:
        sys.exit(__doc__)
    main(*sys.argv[1:])
