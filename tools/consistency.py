"""The same Japanese with more than one English.

python -X utf8 tools/consistency.py [--min N]   JP of at least N characters (default 4), most copies first

Batches are translated side by side, so a line that returns in another batch can come out differently. Differences may be
right (another speaker, another scene): this lists them for a person or agent to judge, it is not a gate.
"""
import argparse
import re
from collections import defaultdict

import textformat


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--min', type=int, default=4)
    least = parser.parse_args().min
    seen = defaultdict(lambda: defaultdict(list))
    for _, _, entries in textformat.docs():
        for e in entries:
            jp = re.sub(r'\s|\{[^{}]*\}|[…・。、！？ー]', '', e['jp'])
            if len(jp) >= least and e.get('en'):
                seen[jp, e.get('speaker')][e['en']].append(e['id'])
    rows = [(k, v) for k, v in seen.items() if len(v) > 1]
    for (jp, speaker), versions in sorted(rows, key=lambda r: -sum(map(len, r[1].values()))):
        print(f'{speaker or "-"} | {jp}')
        for en, ids in sorted(versions.items(), key=lambda v: -len(v[1])):
            print(f'    {len(ids)}x {en}   [{" ".join(ids[:3])}]')
    print(f'{len(rows)} lines with more than one English')


if __name__ == '__main__':
    main()
