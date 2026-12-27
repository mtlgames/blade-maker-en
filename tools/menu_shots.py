"""The menu and tutorial windows of tools/probes.py on the current build, without touching the marker proofs.

python -X utf8 tools/menu_shots.py [scene ...]   -> work/qa/menus/<scene>/fNNNNNN.png (default: every scene)
"""
import concurrent.futures
import sys

import probes


def main(scenes):
    probes.OUT = probes.ROOT / 'work/qa/menus'
    unknown = [s for s in scenes if s not in probes.JOBS]
    if unknown:
        sys.exit(f'unknown scene {unknown}; known: {" ".join(probes.JOBS)}')
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        jobs = {s: pool.submit(probes.capture, s) for s in scenes or probes.JOBS}
        for scene, job in jobs.items():
            if job.exception():
                print(f'{scene}: {str(job.exception())[-600:]}')
                failed += 1
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
