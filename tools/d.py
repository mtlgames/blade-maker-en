"""Disassemble the game's EXE: python -X utf8 tools/d.py ADDR [COUNT] | xref TARGET (compact output)."""
import subprocess
import sys
from pathlib import Path

from skill import SKILL

ROOT = Path(__file__).resolve().parents[1]
EXE = ROOT / 'work/disc/tree/SLPS_017.95'


def run(*args):
    cmd = [sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts/disasm.py'), args[0], str(EXE), *args[1:]]
    out = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    for line in out.stdout.splitlines():
        parts = line.split(None, 2)
        if args[0] == 'dis' and len(parts) > 2:
            print(parts[0][3:], ' '.join(parts[2].split()))
        else:
            print(line)
    print(out.stderr, end='')


if __name__ == '__main__':
    if sys.argv[1] == 'xref':
        run('xref', sys.argv[2])
    else:
        run('dis', sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else '60')
