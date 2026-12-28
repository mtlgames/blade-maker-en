"""Message units: joining Japanese rows, wrapping the English back over the same strings, the choice windows."""
import struct
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import insert  # noqa: E402
import labels  # noqa: E402
import letters  # noqa: E402
import units  # noqa: E402
import vm  # noqa: E402


def record(key, jp, en='', msg='0001', ctx='#10'):
    return {'id': key, 'jp': jp, 'en': en, 'ctx': ctx, 'msg': msg}


def kind(r):
    return 'speaker' if units.split_label(r['jp']) else 'narration' if r['ctx'] == '#30' else 'dialogue'


def test_message(monkeypatch):
    monkeypatch.setattr(units, 'speakers', lambda: {'アレフ': 'Alef'})
    script = [record('1:01', '!0P-#40アレフ!2P1@'), record('1:02', 'ウソは良くない', 'Lying is no good. No good at all, is it?'),
              record('1:03', 'よなぁ、…'), record('1:04', '………', msg='0002')]
    first, second = units.units(script, kind)
    assert (first['id'], first['speaker'], first['jp']) == ('1:02', 'アレフ', 'ウソは良くない / よなぁ、…')
    assert second['en'] == '...' and second['speaker'] == ''
    assert units.expand(script, kind) == {
        '1:01': '{!0}{P-}{#40}Alef{!2}{P1}{@}', '1:02': 'Lying is no good. No good at{@}all, is it?', '1:03': '{#10}',
        '1:04': '...'}
    monkeypatch.setattr(units, 'speakers', dict)
    with pytest.raises(KeyError):
        units.expand(script, kind)


@pytest.mark.parametrize('jp, en', [('…', '...'), ('…？？', '...??'), ('…………！', '....!'), ('！！', '!!'), ('ああ…', '')])
def test_punctuation(jp, en):
    assert units.punctuation(jp) == en


def test_open_row():
    """A string ending in ; leaves its row open for the next message."""
    script = [record('1:02', 'いらっしゃい…;', 'Welcome...', ctx='#30'), record('1:03', 'ませ', 'sir.', msg='0002', ctx='#30')]
    assert units.expand(script, kind) == {'1:02': 'Welcome...{;}', '1:03': ' sir.'}
    script[0]['en'] = '...'  # odd: the half cell left over is the space
    assert units.expand(script, kind) == {'1:02': '...{;}', '1:03': 'sir.'}
    script[0]['en'] = "...I'd as good as run away from home."
    script[1]['en'] = 'No, that was running away.'
    assert units.expand(script, kind) == {'1:02': "...I'd as good as run away from home.{@}{;}",
                                          '1:03': 'No, that was running away.'}


def test_width():
    assert units.width('{%-2}{H2000}/{H2001}') == 9 and units.cells('Odd{#70}one') == 4
    assert units.wrap('one two{@}three', 7) == ['one two', 'three']


def test_colour_run():
    assert insert.english('{#50}red{#10}.') == b'#50' + letters.encode('red.') + b'#10'
    assert insert.english('{#50}blue{#10} is') == b'#50' + letters.encode('blue') + b'#10' + letters.encode(' is')


def test_choice_window():
    box = (64, 36, 64, 32)
    buf = bytearray(b'\2\0') + struct.pack('<B4I', 0xE9, *box) + struct.pack('<B7I', 0x91, 1, *box, 0, 2)
    options = []
    for text in (b'!0ab', b'cd'):
        options.append(len(buf))
        buf += struct.pack('<BH', 0x95, len(buf) + 3 + len(text)) + text
    target = len(buf) + 21
    buf += struct.pack('<B4I2H', 0x96, 64, 36, 2, 0, target, target) + struct.pack('<B4I', 0xEA, *box) + b'\x92'
    items = vm.disassemble(buf)[1]
    insert.widen(items, {options[0]: b'!0' + letters.encode('Tease her a little'), options[1]: letters.encode('Go')})
    (ask, at, frames), = insert.choice_boxes(items)
    assert at == options and [f.op for f in frames] == [0xE9, 0xEA]
    assert [int.from_bytes(x.args[i][1], 'little') for x, i in ((ask, 3), (frames[0], 2), (frames[1], 2))] == [144] * 3
    with pytest.raises(ValueError):
        insert.widen(items, {options[0]: letters.encode('x' * 25)})


def test_label_patch():
    """The overlay patch refuses a file it doesn't know."""
    with pytest.raises(ValueError):
        labels.patch(bytearray(0x8000), b'', 63)
    with pytest.raises(ValueError):
        labels.places(bytearray(0x8000), {k: '{#10}Shop{@}Tavern' for k in labels.PLACES})


def test_place_widths():
    """The maps show as many cells of a name as the table says: two letters each, seven at most."""
    assert labels.place_widths('{#10}Shop{@}Tavern{@}Main Street', 1) == (3, 6)
    with pytest.raises(ValueError):
        labels.place_widths('{#10}A name of 16 ch', 0)
