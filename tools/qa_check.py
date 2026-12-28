"""The phase 8 check: the QA of the build that is on disk now.

    python -X utf8 tools/qa_check.py            exit 0 only if all of this holds for build/blade_maker_en.bin
    python -X utf8 tools/qa_check.py --smoke    also boot it (1 minute)

1. The tour ran on this disc: every run of tools/tour.py and tools/menu_tour.py is marked done with its hash.
2. The read-back found nothing (work/qa/tour/problems.txt is empty) and the map plates are centred (inkbox.py).
3. Every string was shown or has a reason in docs/text_unshown.tsv (tools/text_cover.py).
4. Every sheet has a current ok or fixed verdict of the independent reviewer (qa_gate.py check).
The sheets themselves are not in git (work/), so a fresh clone has to run the tours first: docs/status.md.
"""
import argparse
import subprocess
import sys

import menu_tour
import tour

ROOT = tour.ROOT
PLATE = '190,199,112,13'  # the inside of the maps' name plate, its middle at x 246
OFF = 12  # margins may differ by this much: names sit on a grid of 8 pixels


def skill(script, *args):
    return subprocess.run([sys.executable, '-X', 'utf8', f'{tour.SCRIPTS}/{script}', *map(str, args)], cwd=ROOT,
                          capture_output=True, text=True, encoding='utf-8', errors='replace')


def stale():
    """Runs that are missing or were made on another disc."""
    scenes = [tour.QA / f'tour/run/en/{name}.0' for name in tour.scene_names()]
    blocks = tour.view_folders()
    out = [f.name for f in scenes + blocks if not (f / 'done').exists()
           or not (f / 'done').read_text().startswith(tour.digest('en'))]
    if not blocks:
        out.append('the string viewer')
    for jobs in menu_tour.groups().values():
        for name, spec in jobs.items():
            marker = menu_tour.RUNS / 'en' / name / 'done'
            if not marker.exists() or marker.read_text().strip() != menu_tour.digest('en', spec):
                out.append(name)
    return out


def plates():
    """Map plates whose name is off the middle, or that are blank where the original's isn't."""
    def measure(lang, name, frame):
        shot = menu_tour.RUNS / lang / name / f'f{frame:06d}.png'
        return skill('inkbox.py', shot, PLATE, '--tol', OFF, '--ink', '65,65,65', '--diff', 30)

    out = []
    for name, spec in menu_tour.groups()['maps'].items():
        for frame in spec['shots']:
            done = measure('en', name, frame)
            blank = 'NO INK' in done.stdout and 'NO INK' in measure('jp', name, frame).stdout
            if done.returncode and not blank:
                out.append(f'{name} f{frame}: {(done.stdout + done.stderr).strip()}')
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()
    failed = []

    def step(name, problems):
        print(f'{name}: ' + (f'FAILED, {len(problems)}' if problems else 'ok'))
        for line in problems[:15]:
            print(f'  {line}')
        failed.extend([name] * bool(problems))

    step('tour runs on this disc', stale() if tour.copied() else ['the build changed since the tours'])
    report = tour.QA / 'tour/problems.txt'
    step('text read back', [x for x in report.read_text(encoding='utf-8').splitlines() if x] if report.exists() else ['no tour'])
    step('map plates', plates())
    cover = subprocess.run([sys.executable, '-X', 'utf8', 'tools/text_cover.py'], cwd=ROOT, capture_output=True,
                           text=True, encoding='utf-8', errors='replace')
    step('text coverage', (cover.stdout + cover.stderr).splitlines() if cover.returncode else [])
    gate = skill('qa_gate.py', 'check', 'work/qa/manifest.tsv', 'work/qa/verdicts')
    step('visual verdicts', (gate.stdout + gate.stderr).splitlines() if gate.returncode else [])
    if args.smoke:
        boot = skill('emu.py', 'build/blade_maker_en.cue', '--out', 'work/qa/smoke', '--route',
                     'tools/routes/boot.txt', '--smoke')
        step('smoke', (boot.stdout + boot.stderr).splitlines()[-15:] if boot.returncode else [])
    print('qa_check: ' + ('FAILED' if failed else 'ok'))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
