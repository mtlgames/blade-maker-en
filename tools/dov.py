"""Disassemble a code overlay (BM.BIN 19995-19998, loaded at 0x800C4428).

python -X utf8 tools/dov.py FILE ADDR [COUNT]     list instructions, with the addresses lui/addiu pairs build
python -X utf8 tools/dov.py FILE xref ADDR        instructions that build ADDR
"""
import sys

import capstone

import bmlz
import extract


def listing(fid):
    data = bmlz.unpack(extract.sources()[0][fid])
    md = capstone.Cs(capstone.CS_ARCH_MIPS, capstone.CS_MODE_MIPS32 | capstone.CS_MODE_LITTLE_ENDIAN)
    high, out = {}, []
    for at in range(0, len(data) - 3, 4):
        ins = next(md.disasm(data[at:at + 4], extract.OVERLAY_BASE + at), None)
        if ins is None:
            out.append((extract.OVERLAY_BASE + at, '.word ' + data[at:at + 4][::-1].hex(), None))
            continue
        ops = [o.strip() for o in ins.op_str.replace('(', ',').replace(')', '').split(',')]
        target = None
        if ins.mnemonic == 'lui':
            high[ops[0]] = int(ops[1], 0) << 16
        elif ins.mnemonic in ('addiu', 'ori') and ops[1] in high:
            target = (high[ops[1]] + int(ops[2], 0)) & 0xFFFFFFFF
        elif len(ops) == 3 and ops[2] in high and ins.mnemonic[0] in 'ls' and '(' in ins.op_str:
            target = (high[ops[2]] + int(ops[1] or '0', 0)) & 0xFFFFFFFF
        out.append((ins.address, f'{ins.mnemonic} {ins.op_str}', target))
    return out


def main():
    fid, rows = int(sys.argv[1]), None
    rows = listing(fid)
    if sys.argv[2] == 'xref':
        want = int(sys.argv[3], 16)
        rows = [r for r in rows if r[2] == want or r[1].endswith(f'0x{want:x}')]
    else:
        start, count = int(sys.argv[2], 16), int(sys.argv[3]) if len(sys.argv) > 3 else 60
        rows = [r for r in rows if r[0] >= start][:count]
    for at, text, target in rows:
        print(f'{at:08x} {text}' + (f'   ; {target:08x}' if target else ''))


if __name__ == '__main__':
    main()
