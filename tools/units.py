"""Translation units: whole messages instead of the script's one-line strings.

The game queues one string per text row, so a sentence is cut over several records of script/<file>.json. A unit joins
the rows a message shows after its speaker label. Its English is one flowing text, kept in the "en" of the unit's first
record; `expand` wraps it to the window and gives every string of the message its own English (rows past the first
become a colour directive, which draws nothing). Speaker labels come from script/speakers.tsv.

In a unit's English, {..} holds a directive of the game (docs/re/script.md); {@} is a forced row break.
"""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEAKERS = ROOT / 'script/speakers.tsv'
CONTROL = re.compile(r'(#[0-9a-fA-F]{2}|!\d|P[-1-4]|%[-Z0]\d|H\d+|[ID]\d|[@;])')
# colour and speed, the name, its row break and the voice, then text when the label shares its string with it
LABEL = re.compile(r'(!0(?:P-)?(?:#[0-9a-f]{2})?)([^!#@]*)(@?!2(?:#10)?(?:P[-\d])?@?)(.*)', re.S)
LEAD = re.compile(r'(?:!\d|#[0-9a-fA-F]{2}|@)*')
TAIL = re.compile(r'(?:;|%00|@)*$')
WORDS = re.compile('[ぁ-ヿ一-鿿０-９Ａ-Ｚａ-ｚ]')  # what makes a row more than punctuation
TEXT = ('dialogue', 'narration', 'speaker')
ROW = {'dialogue': 30, 'narration': 40}
DETAIL = 26  # item descriptions: the game wraps by itself every 26 letters
CHOICE = 24  # letters: the widest choice box measured (192 px)
QUEUE = 118  # character cells a message may queue before it is shown (the ring holds 127)
VARIABLE = {'H': 4, 'I': 8, 'D': 2}  # cells a drawn number or name can take


def braces(text):
    """Raw Japanese -> the notation of a unit, {..} around each directive."""
    return ''.join(f'{{{s}}}' if i % 2 else s for i, s in enumerate(CONTROL.split(text)))


def split_label(jp):
    """(before the name, name, after it, text) of a string that starts with a speaker label, else None."""
    m = LABEL.fullmatch(jp)
    return m.groups() if m else None


def body(jp):
    """(leading directives, text, trailing directives) of a row."""
    lead = LEAD.match(jp).group()
    rest = jp[len(lead):]
    tail = TAIL.search(rest).group()
    return lead, rest[:len(rest) - len(tail)], tail


def punctuation(jp):
    """English of a unit that is only punctuation (a silence, "!!"): as long as the Japanese, three dots at least. ''
    for real text."""
    if WORDS.search(jp) or '{' in jp:
        return ''
    dots = re.sub('…+', lambda m: '.' * max(3, len(m[0])), jp.replace(' / ', ' '))
    return unicodedata.normalize('NFKC', dots)


def units(records, kind):
    """[unit] in script order. kind(record) names its box group. A unit: id, file, box, speaker, jp, rows (the raw
    rows), records (its strings, the first one holding the English), en."""
    out, current = [], None
    for r in records:
        box = kind(r)
        file = r['id'].split(':')[0]
        if box not in TEXT:
            jp = body(r['jp'])[1] if box.startswith('choice') else r['jp']
            out.append({'id': r['id'], 'file': file, 'box': box, 'speaker': '', 'jp': braces(jp), 'rows': [r['jp']],
                        'records': [r]})
            current = None
            continue
        label = split_label(r['jp']) if box == 'speaker' else None
        key = (file, r.get('msg'))
        speaker = label[1] if label else ''
        text = label[3] if label else r['jp']
        if label or not current or r.get('msg') is None or current['key'] != key:
            # a page that goes on without a label is still the last speaker's: only shown to translators
            current = {'id': None, 'file': file, 'key': key, 'speaker': speaker, 'rows': [], 'records': []}
            out.append(current)
        if text:
            if not current['rows']:
                current['id'] = r['id']
                current['box'] = 'narration' if r.get('ctx', '').endswith('#30') else 'dialogue'
            current['rows'].append(text)
            current['records'].append(r)
    out = [u for u in out if u['rows']]
    for u in out:
        if 'key' in u:
            u['jp'] = ' / '.join(braces(body(t)[1]).replace('{@}', ' / ') for t in u['rows'])
        u['en'] = u['records'][0]['en'] or punctuation(u['jp'])
    return out


def speakers():
    """{Japanese label: English label}. A label is a plain name: not blank, no directive, listed once."""
    if not SPEAKERS.exists():
        return {}
    out = {}
    for n, line in enumerate(SPEAKERS.read_text(encoding='utf-8').splitlines(), 1):
        if not line:
            continue
        where = f'{SPEAKERS.name}:{n}'
        jp, tab, en = line.partition('\t')
        if not tab or not jp or not en.strip():
            raise ValueError(f'{where}: want a Japanese label, a tab and its English')
        if jp in out:
            raise ValueError(f'{where}: {jp} is listed twice')
        if en != en.strip() or not (en.isascii() and en.isprintable()) or CONTROL.search(en) or set(en) & set('{}'):
            raise ValueError(f'{where}: {en!r} is not a plain name')
        out[jp] = en
    return out


def _runs(text):
    """(letters, cells the game draws by itself) of each piece of a row between directives."""
    digits = 0  # set by {%-3}: how many digits the numbers after it take
    for i, s in enumerate(re.split(r'\{([^{}]+)\}', text)):
        if i % 2 == 0:
            yield len(s), 0
        elif s[0] == '%':
            digits = int(s[-1])
        else:
            yield 0, digits if s[0] == 'H' and digits else VARIABLE.get(s[0], 0)


def cells(text):
    """Character cells the encoder makes of a row: two letters each, a fresh cell after every directive."""
    return sum((letters + 1) // 2 + drawn for letters, drawn in _runs(text))


def width(text):
    """Letters a row takes on screen; a drawn number or name counts as its widest."""
    return sum(letters + 2 * drawn for letters, drawn in _runs(text))


def wrap(text, limit, indent=0):
    """Rows of at most limit letters, broken at spaces and at {@}. indent: letters already on the first row."""
    rows = []
    for part in text.split('{@}'):
        row = ''
        for word in part.split(' '):
            room = limit - (indent if not rows else 0)
            if row and width(row + ' ' + word) > room:
                rows.append(row)
                row = word
            else:
                row = row + ' ' + word if row else word
        rows.append(row)
    return rows


def layout(unit, before=''):
    """The unit's rows on screen. before: the row an earlier message left open (its string ends in ;)."""
    limit = ROW[unit['box']]
    if not before:
        return wrap(unit['en'], limit)
    rows = wrap(before + ' ' + unit['en'], limit)
    if rows[0].startswith(before):
        rest = rows[0][len(before):]
        half_blank = list(_runs(before))[-1][0] % 2  # an odd run ends on half a blank cell: that is the space
        return [rest[1:] if half_blank else rest, *rows[1:]]
    return ['', *wrap(unit['en'], limit)]


def expand(records, kind):
    """{record id: English with directives}. A unit without English is left out, so the build keeps its Japanese."""
    names = speakers()
    out = {}
    open_row = {}  # file -> (the row an earlier message left open, that message's first id)
    for u in units(records, kind):
        file = u['file']
        if not u['en']:
            open_row.pop(file, None)
            continue
        first = u['records'][0]
        if 'key' not in u:
            out[u['id']] = u['en']
            if u['box'].startswith('choice'):
                out[u['id']] = braces(LEAD.match(first['jp']).group()) + u['en']
            if u['box'] == 'detail':
                rows = wrap(u['en'], DETAIL)
                out[u['id']] = ''.join(row.ljust(DETAIL) for row in rows[:-1]) + rows[-1]
            continue
        before, opener = open_row.pop(file, ('', None))
        rows = layout(u, before)
        if before and not rows[0]:
            # {@} marks the glyph before it (docs/re/script.md), so the break goes at the end of the earlier string
            rows = rows[1:]
            out[opener] = '{@}{;'.join(out[opener].rsplit('{;', 1))
        lead = body(u['rows'][0])[0]
        tail = body(u['rows'][-1])[2]
        if tail.startswith(';'):
            open_row[file] = rows[-1], first['id']
        out[first['id']] = braces(lead) + '{@}'.join(rows) + braces(tail)
        for r in u['records'][1:]:
            out[r['id']] = '{#10}' if u['box'] == 'dialogue' else '{#30}'
    for r in records:
        label = split_label(r['jp']) if kind(r) == 'speaker' else None
        if not label or label[3] and r['id'] not in out:
            continue
        before, name, after, _ = label
        if name and name not in names:
            raise KeyError(f"{r['id']}: speaker {name!r} is not in {SPEAKERS.name}")
        out[r['id']] = braces(before) + names.get(name, '') + braces(after) + out.get(r['id'], '')
    return out


def load():
    """(records, kind function) of the whole script."""
    import extract
    import insert
    fields = insert.fields(extract.scripts(extract.sources()[0]))
    records = insert.records()
    return records, lambda r: insert.group(r, *fields)


if __name__ == '__main__':
    all_records, group = load()
    for unit in units(all_records, group):
        print(json.dumps({k: unit[k] for k in ('id', 'box', 'speaker', 'jp', 'en')}, ensure_ascii=False))
