"""String viewer: show script strings in the game's own message box, one shot per box.

    python -X utf8 tools/debug/view.py ID [ID ..] [--out work/qa/view] [--disc CUE]

ID is <file> (every string of that script, e.g. 12000) or <file>:<offset>, the ids of script/<file>.json.
It builds a synthetic script (strings, 0x97 message op, 0x92 wait) that warp.lua writes over the loaded script's
buffer, then pages through it. Shots land in OUT/<block>/vNNNN.png; OUT/index.tsv maps each shot to its ids.
"""
import argparse
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))

import bmarc  # noqa: E402
import bmlz  # noqa: E402
import vm  # noqa: E402
from skill import SKILL  # noqa: E402

DISC = ROOT / 'rom/Blade Maker (Japan).cue'
LIMIT = 0x7000  # a synthetic script stays well under the 57,344 bytes a script may use
COLOUR = b'#30'
WAIT = 0x92
HOST = '2090'  #the scene whose window and background the strings are shown in
# a string of nothing but control codes (speaker window, colour, new line) draws no text
DIRECTIVES = re.compile(rb'(?:#[0-9A-Fa-f]{2}|![0-9](?:P[0-9-])?|@| )*')


def messages(data):
    """[(offsets of the strings, [string bytes], 0x97 operand)]: the strings one message op shows.

    A string that no 0x97 shows (menu items, names) gets a box of its own.
    """
    out = []
    items = vm.disassemble(data)[1]
    ops = {x.at: x for x in items}
    for msg, group in vm.messages(items):
        if msg is not None:
            operand = ops[msg].args[0][1]
            out.append(([at for at, _ in group], [text for _, text in group], operand))
        else:
            out += [([at], [COLOUR, text], struct.pack('<I', 2)) for at, text in group
                    if not DIRECTIVES.fullmatch(text)]
    return out


def assemble(msgs):
    """Script bytes for msgs, and the offset of each message's 0x97 opcode."""
    buf = bytearray(struct.pack('<H', 2))
    shows = []
    for _, strings, operand in msgs:
        for text in strings:
            end = len(buf) + 3 + len(text)
            buf += struct.pack('<BH', 0x95, end) + text
        shows.append(len(buf))
        buf += b'\x97' + operand + bytes([WAIT])
    buf += bytes([WAIT]) * 16
    return bytes(buf), shows


def chunks(msgs):
    size, block = 0, []
    for m in msgs:
        need = sum(3 + len(s) for s in m[1]) + 6
        if block and size + need > LIMIT:
            yield block
            size, block = 0, []
        block.append(m)
        size += need
    if block:
        yield block


def select(ids, files, original=None):
    msgs, labels = [], []
    for spec in ids:
        script, _, offset = spec.partition(':')
        data = bmlz.unpack(files[int(script)])
        found = messages(data)
        if original is not None:
            # The ID in script/ is always the original address, even on a relocated disc.
            old = vm.strings(vm.disassemble(bmlz.unpack(original[int(script)]))[1])
            new = vm.strings(vm.disassemble(data)[1])
            source = {b: a for (a, _), (b, _) in zip(old, new, strict=True)}
            found = [([source[o] for o in offsets], texts, op) for offsets, texts, op in found]
        if offset:
            found = [m for m in found if int(offset, 16) in m[0]]
        if not found:
            sys.exit(f'view.py: no string {spec}')
        msgs += found
        labels += [' '.join(f'{int(script)}:{o:04x}' for o in m[0]) for m in found]
    return msgs, labels


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('ids', nargs='+')
    ap.add_argument('--out', default=str(ROOT / 'work/qa/view'))
    ap.add_argument('--disc', default=str(DISC), help='disc image to boot')
    ap.add_argument('--bm', default=str(bmarc.BM), help="BM.BIN the strings are read from (the disc's own)")
    args = ap.parse_args()
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    base = bmarc.load() if Path(args.bm).resolve() != bmarc.BM else None
    msgs, labels = select(args.ids, bmarc.load(args.bm), base)
    index, shot = [], 0
    for n, block in enumerate(chunks(msgs)):
        script, shows = assemble(block)
        run = out / f'b{n:02d}'
        run.mkdir(exist_ok=True)
        (run / 'script.bin').write_bytes(script)
        (run / 'shows.txt').write_text(' '.join(str(s) for s in shows), encoding='ascii')
        index += [f'b{n:02d}/v{i:04d}.png\t{labels[shot + i]}' for i in range(len(block))]
        shot += len(block)
        frames = 4000 + 260 * len(block)
        cmd = [sys.executable, '-X', 'utf8', str(Path(SKILL) / 'scripts/emu.py'), args.disc, '--out', str(run),
               '--debugger', '--frames', str(frames), '--script', str(ROOT / 'tools/debug/warp.lua'),
               '--var', f"SCENE='{HOST}'", '--var', f"VIEW='{(run / 'script.bin').as_posix()}'",
               '--var', f"SHOWS='{(run / 'shows.txt').as_posix()}'", '--sheet']
        subprocess.run(cmd, check=True, cwd=ROOT)
        missing = [i for i in range(len(block)) if not (run / f'v{i:04d}.png').exists()]
        if missing:
            sys.exit(f'view.py: block {n}: {len(missing)} of {len(block)} boxes not shown, first {missing[:5]}')
    (out / 'index.tsv').write_text('\n'.join(index) + '\n', encoding='utf-8')
    print(f'{shot} boxes, index {out / "index.tsv"}')


if __name__ == '__main__':
    main()
