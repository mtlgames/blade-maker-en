"""The script VM: instruction layout of every opcode, a disassembler and a relocating reassembler.

A script file is `u16 header length`, (length - 2) / 2 u16 entry offsets, then code. Every offset in it (entry table,
jump and call targets, jump tables, the end of an inline string) is absolute from the start of the file, so changing a
string's length means rewriting all of them: `assemble` does that. Layouts come from the handlers in the EXE (table at
0x8004DE08, operand reader 0x8001404C; docs/re/script.md).
"""
import struct
from dataclasses import dataclass, field

# Operand kinds:
#   v  value: 4 bytes (u16 value or variable number, u16 flags: 1 variable, 2 indirect, 0x8000 constant)
#   r  variable reference: 4 bytes
#   p  (u16 script, u16 entry) pair
#   j  u16 offset in this file (jump or call target)
#   b  u8
#   s  inline string: u16 end offset, then the bytes up to it
SPEC = {
    0x63: 'v', 0x64: 'j', 0x65: 'vv', 0x66: 'j', 0x67: 'vv', 0x68: '', 0x69: 'j', 0x6A: 'j', 0x6B: 'j', 0x6C: 'j',
    0x6D: 'vvj', 0x6E: 'vvj', 0x6F: 'vvj', 0x70: 'vvj', 0x71: 'vvj', 0x72: 'vvj', 0x73: 'v', 0x74: 'v',
    0x75: 'vv', 0x76: 'vv', 0x77: 'vv', 0x78: 'vv', 0x79: 'v', 0x7A: 'vj', 0x7B: 'vj',
    **{op: 'rv' for op in range(0x7C, 0x89)}, 0x89: 'r', 0x8A: 'v', 0x8B: '', 0x8C: 'v', 0x8D: 'vv', 0x8F: 'v',
    0x90: 'vv', 0x91: 'vvvvvvv', 0x92: '', 0x93: 'v', 0x94: '', 0x95: 's', 0x96: None, 0x97: 'v', 0x99: '',
    0x9A: 'v', 0x9B: 'vvv', 0x9C: 'v', 0x9D: 'vvvv', 0x9E: 'rv', 0x9F: 'r', 0xA0: 'rv', 0xA1: 'rv', 0xA2: 'rv',
    0xA3: 'rvv', 0xA4: 'v', 0xA5: 'v' * 12, 0xA6: '', 0xA7: 'v', 0xA8: 'v', 0xA9: 'vv', 0xAA: 'vv', 0xAB: None,
    0xAC: 'rv', 0xAD: 'v', 0xAE: None, 0xAF: None, 0xB0: 'v', 0xB1: 'v', 0xB2: 'v', 0xB3: '', 0xB4: 'v', 0xB5: 'v',
    0xB6: '', 0xB7: None,0xB8: '', 0xB9: 'vvv', 0xBE: 'v' * 8, 0xBF: '', 0xC0: None, 0xC1: '', 0xC3: 'v',
    0xC5: 'vv', 0xC6: 'vv', 0xC7: 'v' * 7, 0xC8: 'v', 0xC9: 'vr', 0xCA: 'vvvvv', 0xCB: 'v', 0xCC: 'vv',
    0xCD: 'vvvvv', 0xCE: 'vj', 0xD1: 'vv', 0xD2: 'vv', 0xD3: 'v', 0xD4: None, 0xD5: 'vv', 0xD6: 'vvs', 0xD7: 'v',
    0xD8: 'vv', 0xD9: 'vv', 0xDA: 'vv', 0xDB: 'v', 0xDC: 'v', 0xDD: 'vvv', 0xDE: 'v', 0xDF: 'v' * 7, 0xE0: 'vvvv',
    0xE1: 'v', 0xE2: 'v' * 9, 0xE3: 'vvvv', 0xE4: 'v', 0xE5: 'v', 0xE6: 'v' * 6, 0xE7: 'v' * 8, 0xE8: '',
    0xE9: 'vvvv', 0xEA: 'vvvv', 0xEB: '', 0xEC: '', 0xED: 'v', 0xEE: '', 0xEF: '', 0xF0: 'b', 0xF1: '',
    0xF2: 'v' * 8, 0xF3: 'v', 0xF4: 'rrr', 0xF5: '', 0xF6: '', 0xF7: 'vv', 0xF8: 'b', 0xF9: 'vvvrv', 0xFA: '',
}


class Bad(Exception):
    pass


@dataclass
class Ins:
    at: int
    op: int
    args: list = field(default_factory=list)  # (kind, value): v and r hold 4 bytes, j an offset, s the string bytes
    end: int = 0


def _variants(data, ins, pos):
    """Opcodes whose layout depends on the data: 96, AB, AE, AF, B7, C0, D4."""
    op = ins.op

    def byte():
        nonlocal pos
        ins.args.append(('b', data[pos]))
        pos += 1
        return data[pos - 1]

    def values(n, kind='v'):
        nonlocal pos
        for _ in range(n):
            ins.args.append((kind, bytes(data[pos:pos + 4])))
            pos += 4

    def constant():
        """The last value operand, which must be a constant."""
        value, flags = struct.unpack('<HH', ins.args[-1][1])
        if flags & 1 and not flags & 0x8000:
            raise Bad(f'{ins.at:04x}: opcode {op:02x} with a variable table size')
        return value

    def table(count):
        nonlocal pos
        for _ in range(count):
            ins.args.append(('j', struct.unpack_from('<H', data, pos)[0]))
            pos += 2

    if op == 0xAB:
        if byte() == 0:
            values(2)
    elif op == 0xC0:
        sub = byte()
        if sub == 1:
            values(1, 'r')
        elif sub in (2, 3):
            values(2)
        elif sub in (4, 5, 6):
            values(1)
    elif op == 0xD4:
        sub = byte()
        values({0: 4, 1: 1}.get(sub, 0))
    elif op == 0xAF:  # call table: index, count, count targets
        values(2)
        table(constant())
    elif op == 0x96:  # choice: two window values, count, result variable, one target per choice
        values(3)
        count = constant()
        values(1, 'r')
        table(count)
    elif op == 0xB7:  # call-file table: index, count, count (script, entry) pairs
        values(2)
        values(constant(), 'p')
    elif op == 0xAE:  # jump table: index, then targets up to the first one
        values(1)
        low = len(data)
        while pos < low:
            target = struct.unpack_from('<H', data, pos)[0]
            if not pos < target < len(data):
                break
            low = min(low, target)
            table(1)
    return pos


def decode(data, at):
    """The instruction at offset at."""
    op = data[at]
    if op not in SPEC:
        raise Bad(f'{at:04x}: no opcode {op:02x}')
    ins = Ins(at, op)
    pos = at + 1
    spec = SPEC[op]
    try:
        if spec is None:
            pos = _variants(data, ins, pos)
        else:
            for kind in spec:
                if kind in 'vr':
                    ins.args.append((kind, bytes(data[pos:pos + 4])))
                    pos += 4
                elif kind == 'j':
                    ins.args.append((kind, struct.unpack_from('<H', data, pos)[0]))
                    pos += 2
                elif kind == 'b':
                    ins.args.append((kind, data[pos]))
                    pos += 1
                else:
                    end = struct.unpack_from('<H', data, pos)[0]
                    if not pos + 2 <= end <= len(data):
                        raise Bad(f'{at:04x}: string ends at {end:04x}')
                    ins.args.append((kind, bytes(data[pos + 2:end])))
                    pos = end
    except (IndexError, struct.error):
        raise Bad(f'{at:04x}: opcode {op:02x} runs past the end') from None
    if pos > len(data):
        raise Bad(f'{at:04x}: opcode {op:02x} runs past the end')
    ins.end = pos
    return ins


def entries(data):
    """The entry offsets in the header."""
    size = struct.unpack_from('<H', data)[0]
    if size < 2 or size % 2 or size > len(data):
        raise Bad(f'header length {size}')
    return list(struct.unpack_from(f'<{size // 2 - 1}H', data, 2))


def is_text(block):
    """Whether the bytes between two entry offsets are a string rather than code.

    Code has 4-byte operands, so it holds NULs; no opcode is below 0x63, where the strings' directives (# ! @) are.
    A NUL-free block with a two-byte character is Japanese, even if its bytes happen to read as opcodes too.
    """
    if not block or 0 in block:
        return False
    try:
        text = block.decode('cp932')
    except UnicodeDecodeError:
        return False
    return block[0] < 0x63 or len(text) < len(block)


def _code(data, a, b):
    """The instructions of data[a:b], or None if they don't end exactly at b.

    At the end of the file, stray bytes may follow the last jump or return: they are kept as data (kind x).
    """
    out = []
    at = a
    try:
        while at < b:
            out.append(decode(data, at))
            at = out[-1].end
    except Bad:
        if b == len(data) and out and out[-1].op in (0x64, 0x65, 0x68):
            return out + [Ins(at, None, [('x', bytes(data[at:b]))], b)]
        return None
    return out if at == b else None


def disassemble(data):
    """(entry offsets, [items]) of a whole script, in file order from the end of the header.

    The header's u16s (its length is entry 0) cut the file into blocks. A block holds code, or a string the game reads
    by entry number up to the next entry, or other data (number lists). An item is an instruction, or (op None) a
    whole block: a string (kind t) or data (kind x).
    """
    table = entries(data)
    start = struct.unpack_from('<H', data)[0]
    bounds = sorted({start, len(data), *table})
    out = []
    for a, b in zip(bounds, bounds[1:]):
        if a < start:
            raise Bad(f'entry {a:04x} inside the header')
        block = data[a:b]
        if is_text(block):
            out.append(Ins(a, None, [('t', bytes(block))], b))
        else:
            code = _code(data, a, b)
            out += code if code is not None else [Ins(a, None, [('x', bytes(block))], b)]
    starts = {ins.at for ins in out} | {len(data)}
    for target in table:
        if target not in starts:
            raise Bad(f'entry {target:04x} is not an instruction')
    for ins in out:
        for kind, value in ins.args:
            if kind == 'j' and value not in starts:
                raise Bad(f'{ins.at:04x}: target {value:04x} is not an instruction')
    return table, out


def messages(items):
    """[(message id or None, [(item offset, bytes)])]: the strings in file order, grouped by the message op (0x97)
    that shows them. Its operand is the number of strings before it."""
    groups = []
    run = []
    for ins in items:
        if ins.op == 0x95:
            run.append((ins.at, ins.args[0][1]))
            continue
        if ins.op == 0x97 and run:
            count = int.from_bytes(ins.args[0][1][:2], 'little')
            if 0 < count <= len(run):
                if count < len(run):
                    groups.append((None, run[:-count]))
                groups.append((ins.at, run[-count:]))
                run = []
        if run:
            groups.append((None, run))
            run = []
        groups += [(None, [(ins.at, value)]) for kind, value in ins.args if kind in 'st']
    if run:
        groups.append((None, run))
    return groups


def strings(items):
    """[(item offset, bytes)] of every string: inline (kind s) and entry-indexed (kind t)."""
    return [(ins.at, value) for ins in items for kind, value in ins.args if kind in 'st']


def assemble(table, items, replace=None):
    """Script bytes, with replace ({item offset: new string bytes}) applied and every offset moved to match."""
    replace = replace or {}
    unused = set(replace) - {at for at, _ in strings(items)}
    if unused:
        raise Bad(f'no string at {sorted(f"{at:04x}" for at in unused)}')

    def size(ins):
        old = sum(len(v) for k, v in ins.args if k in 'st')
        return ins.end - ins.at + (len(replace[ins.at]) - old if ins.at in replace else 0)

    header = 2 + 2 * len(table)
    moved = {}
    pos = header
    for ins in items:
        moved[ins.at] = pos
        pos += size(ins)
    if items:
        moved[items[-1].end] = pos
    if pos > 0xFFFF:
        raise Bad(f'script grows to {pos} bytes, over the 16-bit offsets')
    out = bytearray(struct.pack(f'<{len(table) + 1}H', header, *(moved[t] for t in table)))
    for ins in items:
        if ins.op is not None:
            out.append(ins.op)
        for kind, value in ins.args:
            if kind in 'vrpx':
                out += value
            elif kind == 'j':
                out += struct.pack('<H', moved[value])
            elif kind == 'b':
                out.append(value)
            elif kind == 't':
                out += replace.get(ins.at, value)
            else:
                text = replace.get(ins.at, value)
                out += struct.pack('<H', len(out) + 2 + len(text)) + text
    return bytes(out)
