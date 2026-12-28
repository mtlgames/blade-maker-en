"""The review gate: a verdict holds only for the text that was reviewed, and no finding is settled without a trace."""
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import batches  # noqa: E402
import reviews  # noqa: E402
import settle  # noqa: E402

REPORT = '''### Issues
#### Critical
None.
#### Important
- 15520:00d3 - asks whether she has grown - the line insults her; 15520:0239 must match - "Grown any?"
#### Minor (deferred to the polish pass)
15060:061d / 15060:0702 - a danger - cumbersome - "It's dangerous."
### Assessment
issue - one joke is reversed.
'''


def test_findings():
    (level, joke), (minor, danger) = settle.findings(REPORT)
    assert (level, minor) == ('important', 'minor')
    assert settle.flagged(joke) == ['15520:00d3']  # not the neighbour its explanation names
    assert settle.flagged(danger) == ['15060:061d', '15060:0702']


def test_changed():
    saw = {'1000:0001': batches.digest('old'), '1000:0002': batches.digest('old')}
    both = '1000:0001 / 1000:0002 - gist'
    assert settle.changed(both, saw, {'1000:0001': 'new', '1000:0002': 'new'})
    assert not settle.changed(both, saw, {'1000:0001': 'new', '1000:0002': 'old'})
    assert not settle.changed('no id here', saw, {})


def test_minors_keep_their_decision():
    found = [('minor', '1000:0001 - a'), ('minor', '1000:0002 - b'), ('important', '1000:0003 - c')]
    saw = {'1000:0001': batches.digest('old'), '1000:0002': batches.digest('old')}
    now = {'1000:0001': 'new', '1000:0002': 'old'}
    text = settle.file_minors('# Polish\n', 'b001', found, saw, now)
    assert text == '# Polish\n- [x] 1000:0001 - a\n  fixed (b001)\n- [ ] 1000:0002 - b\n  open (b001)\n'
    waived = text.replace('- [ ] 1000:0002 - b\n  open (b001)', '- [x] 1000:0002 - b\n  waived: fits the voice')
    assert settle.file_minors(waived, 'b001', found, saw, now) == waived
    assert settle.file_minors(text, 'b001', found, saw, {**now, '1000:0002': 'new'}).endswith(
        '- [x] 1000:0002 - b\n  fixed (b001)\n')


@pytest.fixture
def chapter(tmp_path, monkeypatch):
    for name in ('chapters', 'reports'):
        (tmp_path / name).mkdir()
    turned_down = tmp_path / 'rejected.tsv'
    turned_down.write_text('# id<TAB>reason\n')
    monkeypatch.setattr(reviews, 'REJECTED', turned_down)
    kind = reviews.KINDS['story']
    monkeypatch.setitem(reviews.KINDS, 'story', (kind[0], tmp_path / 'chapters', tmp_path / 'reports', kind[3]))
    text = tmp_path / 'chapters/01_one.txt'
    text.write_text('>> 1000:0001 | Alef | JP\n   Hello.\n', encoding='utf-8')
    (tmp_path / 'reports/01_one.md').write_text('### Assessment\nok', encoding='utf-8')
    (tmp_path / 'reports/01_one.sha1').write_text(reviews.digest('story', text.stem, text.read_text(encoding='utf-8')))
    return text, turned_down


def test_report_goes_stale_with_the_text(chapter):
    text, _ = chapter
    assert reviews.current('story', text)
    text.write_text('>> 1000:0001 | Alef | JP\n   Goodbye.\n', encoding='utf-8')
    assert not reviews.current('story', text)


def test_report_goes_stale_when_a_finding_is_turned_down(chapter):
    text, turned_down = chapter
    turned_down.write_text('2000:0001\tanother chapter\n')
    assert reviews.current('story', text)
    turned_down.write_text('1000:0001\tthe reviewer is wrong\n')
    assert not reviews.current('story', text)


@pytest.mark.parametrize('en, bad', [("{I4}'s not done", True), ('the {H001}th day', True), ('Still working on {I4}, pal.', False),
                                     ('{H001}G', False), ('{I4} is done', False)])
def test_suffix_on_a_variable(en, bad):
    assert any('glued' in p for p in batches.problems({'jp': en}, en, [])) == bad


@pytest.mark.parametrize('en, bad', [('{#f0}{I0}  {@}is complete!', True), ("{I3} isn't ready yet.", True),
                                     ('{I0} needs another {D0}-day stretch.', True), ('Here is a {I1}.', True),
                                     ('{#f0}{I0}  {@}Now complete!', False), ("I haven't finished {I3} yet.", False),
                                     ('{I1}? Another {D1}-day wait.', False)])
def test_item_name_can_be_plural(en, bad):
    assert any('singular' in p for p in batches.problems({'jp': en}, en, [])) == bad
