"""English insertion. Markers exercise the same slots and relocation as the translation."""
import json
import re
import subprocess
from pathlib import Path

import bmlz
import extract
import letters
import vm

ROOT = Path(__file__).resolve().parents[1]
CONTROL = re.compile(r'(#[0-9a-fA-F]{2}|!\d|P[-1-4]|%[-Z0]\d|H\d+|[ID]\d|[@;])')
DIGITS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def records():
    return [r for p in sorted((ROOT / 'script').glob('*.json'))
            for r in json.loads(p.read_text(encoding='utf-8'))]


def short(n):
    assert 0 <= n < 36**3
    return ''.join(DIGITS[n // d % 36] for d in (1296, 36, 1))


def fields(parsed):
    """Indexed strings, and the width argument of op 91 for each choice."""
    indexed, choices = set(), {}
    for fid, (_, _, items) in parsed.items():
        width = None
        for x in items:
            key = f'{fid}:{x.at:04x}'
            if x.op is None and x.args[0][0] == 't':
                indexed.add(key)
            if x.op == 0x91:
                width = int.from_bytes(x.args[3][1], 'little')
            if x.op == 0x95 and x.args[0][1] == b'#E0':
                choices[f'{fid}:{x.end:04x}'] = width
    return indexed, choices


def group(r, indexed, choices):
    key = r['id']
    if 'table' in r:
        return r['table']
    if key.startswith('exe:'):
        return 'assert'
    if 'max' in r:
        return {'4564': 'completed', '4654': 'empty', '4448': 'recipe',
                '4684': 'categories', '46c4': 'attributes'}.get(key[-4:], 'warning')
    if key in choices:
        return f'choice{choices[key]}'
    if key.startswith('19990:'):
        return 'detail'
    if key in indexed:
        file, offset = key.split(':')
        fid, at = int(file), int(offset, 16)
        if fid == 10001:
            return 'options'
        if fid in (11100, 11150, 19000, 19020):
            if r['jp'].startswith('#f0'):
                return 'haggle'
            return 'sell' if at < {11100: 0x5c1, 19000: 0x67}.get(fid, 0xffff) else 'sales-help'
        if fid in (11300, 12500):
            return 'map'
        if fid == 19010 and at != 0x329:
            return 'forge-help'
        if fid == 11310:
            if 0x529 <= at <= 0x57e or at == 0x1120:
                return 'system'
            if at == 0xf81:
                return 'card-heading'
            if at in (0xf1e, 0xf31, 0xf59):
                return 'card-slot'
            if at >= 0xcfd and at != 0x1137:
                return 'card'
        if fid in (11310, 12530):
            if at in (0x889, 0x8bf, 0xec9, 0xeff):
                return 'roster'
            if at in (0x905, 0xf45):
                return 'equipment'
            if at in (0x916, 0xf56):
                return 'interest'
            if at in (0x98b, 0xf8e):
                return 'stats'
            if (fid == 11310 and 0x9ed <= at <= 0xca0) or (fid == 12530 and 0xff0 <= at <= 0x12a3):
                return 'profile'
        if r['jp'].startswith('#f0') and '移動しない' in r['jp']:
            return 'leave'
        if r['jp'].startswith('#10'):
            if 'H20' in r['jp']:
                return 'price' if '%-2' not in r['jp'] else 'stock'
            return 'wares'
        if fid == 10000 or key == '11310:1137':
            return 'music'
        return 'menu'
    if r['jp'].startswith('!0') and '!2' in r['jp']:
        return 'speaker'
    return 'narration' if r.get('ctx', '').endswith('#30') else 'dialogue'


def marker(r, tag, kind):
    if kind == 'assert':
        return tag.encode('ascii')
    if kind in ('item', 'material', 'enemy'):
        return letters.encode(tag + ' abcdefghij')
    if kind == 'price':
        return b'#10' + letters.encode(tag + ' 12345')
    if kind == 'detail':
        rows = 5 if r['id'] == '19990:00d0' else 4
        return letters.encode(''.join(f'{tag} row {i} abcdefghijklmn' for i in range(1, rows + 1)))
    if 'max' in r:
        # Code overlays use fixed memcpy and parse exactly the source byte count.
        # Keep the cell grid used by the sprite UVs too.
        data = bytearray()
        for i, chunk in enumerate(CONTROL.split(r['jp'])):
            if i % 2:
                data += chunk.encode('ascii')
            elif chunk:
                data += letters.encode((tag + ' abcdefghijklmnopqrstuvwxyz012345')[:2 * len(chunk)])
        assert len(data) == len(r['jp'].encode('cp932'))
        return bytes(data)
    limit = {'narration': 40, 'options': 14, 'system': 14, 'menu': 12, 'map': 14,
             'music': 28, 'wares': 14, 'roster': 12, 'equipment': 16,
             'profile': 26, 'interest': 18, 'forge-help': 18,
             'sell': 8, 'leave': 10, 'card-heading': 14, 'card-slot': 32,
             'sales-help': 16, 'haggle': 28}.get(kind, 30)
    if kind.startswith('choice'):
        limit = int(kind[6:]) // 8
    data = bytearray()
    first = True
    for i, chunk in enumerate(CONTROL.split(r['jp'])):
        if i % 2:
            data.extend(chunk.encode('ascii'))
        elif chunk:
            n = 15 if first and kind == 'speaker' else limit
            if any(c in r['jp'] for c in '%HI') or (r['jp'].count('#') > 1 and kind != 'music'):
                n = 6 if first else 2
            if kind == 'stock':
                n = 14 if first else 4
            value = (tag + ' The quick brown fox jumps over the lazy dog. ABCDEF')[:n]
            data.extend(letters.encode(value))
            first = False
    assert not first, r
    return bytes(data)


def slot(data, at, size, value):
    if len(value) > size:
        raise ValueError(f'{at:x}: {len(value)} bytes exceed {size}: {value!r}')
    assert data[at + size] == 0
    data[at:at + size] = value.ljust(size, b'\0')


def patch(tree, files, markers=False):
    exe = tree / 'SLPS_017.95'
    body = bytearray(exe.read_bytes())
    parsed = extract.scripts(files)
    indexed, choices = fields(parsed)
    scripts, overlays, changes = {}, {}, {}
    report = ['id\tgroup\ttag\tencoded']
    for i, r in enumerate(records()):
        key = r['id']
        fid, addr = key.split(':')
        at = int(addr, 16)
        kind = group(r, indexed, choices)
        tag = '[' + short(i) + ']'
        if markers:
            value = marker(r, tag, kind)
            assert tag in letters.decode(value), key
            report.append(f'{key}\t{kind}\t{tag}\t{value.hex()}')
        elif r['en']:
            value = r['en'].encode('ascii') if kind == 'assert' else english(r['en'])
        else:
            continue
        if fid == 'exe':
            slot(body, at - extract.EXE_BASE + 0x800, r['max'], value)
        elif 'max' in r:
            if len(value) != len(r['jp'].encode('cp932')):
                raise ValueError(f'{key}: overlay copy requires exactly the original byte count')
            if int(fid) not in overlays:
                overlays[int(fid)] = bytearray(bmlz.unpack(files[int(fid)]))
            slot(overlays[int(fid)], at - extract.OVERLAY_BASE, r['max'], value)
        else:
            scripts.setdefault(int(fid), {})[at] = value
    if markers:
        (tree.parent / 'markers.tsv').write_text('\n'.join(report) + '\n', encoding='utf-8')
    exe.write_bytes(body)
    (tree / 'letters.dat').write_bytes(letters.bitmap())
    subprocess.run([ROOT / 'tools/armips/armips.exe', ROOT / 'tools/asm/letters.asm', '-erroronwarning'],
                   check=True, cwd=tree)
    (tree / 'letters.dat').unlink()
    for fid, edits in scripts.items():
        data, table, items = parsed[fid]
        new = vm.assemble(table, items, edits)
        if len(new) > (0x3000 if fid == 19990 else 0xb000):
            raise ValueError(f'{fid}: {len(new)} bytes exceeds script arena')
        if new != data:
            changes[fid] = new
    changes.update(overlays)
    for fid, data in changes.items():
        raw = files[fid]
        if raw.startswith(bmlz.MAGIC):
            changes[fid] = bmlz.compress(data, int.from_bytes(raw[8:10], 'little'))
            assert bmlz.unpack(changes[fid]) == data
    return changes


def english(text):
    """Brace-delimited directives. Everything else is printable, including punctuation."""
    out = bytearray()
    for i, chunk in enumerate(re.split(r'\{([^{}]+)\}', text)):
        if i % 2:
            if not CONTROL.fullmatch(chunk):
                raise ValueError(f'unknown control {chunk!r}')
            out += chunk.encode('ascii')
        else:
            out += letters.encode(chunk)
    return bytes(out)
