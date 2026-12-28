"""tools/disc_check.py and the box gate reject each kind of bad build, on a real build (needs the dump and tools)."""
import shutil
import struct
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / 'tools'))
import batches  # noqa: E402
import bmarc  # noqa: E402
import bmlz  # noqa: E402
import boxes  # noqa: E402
import build  # noqa: E402
import disc_check  # noqa: E402
import extract  # noqa: E402
import insert  # noqa: E402
import labels  # noqa: E402
import letters  # noqa: E402
import screens  # noqa: E402
import units  # noqa: E402

DUMP = build.CUE.with_suffix('.bin')
ARMIPS = build.ROOT / 'tools/armips/armips.exe'
pytestmark = pytest.mark.skipif(not (DUMP.is_file() and ARMIPS.is_file()), reason='needs the dump and armips')

ENTRY = 0x80033118  # an instruction of the EXE that nothing writes


def flip(data, at):
    out = bytearray(data)
    out[at] ^= 1
    return bytes(out)


@pytest.fixture(scope='module')
def disc(tmp_path_factory):
    """A real build made while work/disc holds a corrupted EXE, and the dump unpacked: both unpacked discs."""
    folder = tmp_path_factory.mktemp('disc')
    original, built, cache = folder / 'original', folder / 'built', folder / 'cache'
    build.unpack(original)
    shutil.copytree(original, cache)
    exe = cache / 'tree' / disc_check.EXE
    exe.write_bytes(flip(exe.read_bytes(), disc_check.exe_offset(ENTRY)))
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(build, 'DISC', cache)
        patch.setattr(build, 'BUILD', folder / 'build')
        (folder / 'build').mkdir()
        image = build.build()
    disc_check.unpack_image(image.with_suffix('.cue'), built)
    return original, built, cache


@pytest.fixture(scope='module')
def parts(disc):
    original, built, _ = disc
    old = (original / 'tree/BM.BIN').read_bytes()
    exe = (original / 'tree' / disc_check.EXE).read_bytes()
    files = bmarc.load(original / 'tree/BM.BIN')
    problems, planned = disc_check.plan(files, exe, insert.records())
    assert problems == []
    return {'old': old, 'new': (built / 'tree/BM.BIN').read_bytes(), 'files': files, 'exe': exe,
            'built_exe': (built / 'tree' / disc_check.EXE).read_bytes(),
            'built': bmarc.load(built / 'tree/BM.BIN'), 'plan': planned,
            'overlays': [bmlz.unpack(files[fid]) for fid in extract.OVERLAYS]}


def archive_with(parts, replaced):
    """The built BM.BIN with some files replaced."""
    return build.archive(parts['new'], replaced)


def repacked(parts, fid, data):
    raw = parts['files'][fid]
    return bmlz.compress(data, int.from_bytes(raw[8:10], 'little')) if raw.startswith(bmlz.MAGIC) else data


def check(parts, new):
    return disc_check.check_archive(parts['old'], new, parts['plan'])[0]


def test_the_build_passes(disc):
    original, built, _ = disc
    assert disc_check.verify(original, built, insert.records())[0] == []


def test_corrupted_cache(disc):
    original, built, cache = disc
    assert (built / 'tree' / disc_check.EXE).read_bytes()[disc_check.exe_offset(ENTRY)] == \
        (original / 'tree' / disc_check.EXE).read_bytes()[disc_check.exe_offset(ENTRY)]
    assert any(disc_check.EXE in p for p in disc_check.stale_cache(cache, original))
    assert disc_check.stale_cache(original, original) == []


def test_exe(parts):
    exe, new, writes = parts['exe'], parts['built_exe'], parts['plan']['exe']
    run = lambda data: disc_check.check_exe(exe, data, writes, parts['overlays'])  # noqa: E731
    assert run(new) == []
    assert run(exe)  # untouched: every write is missing
    assert any('outside' in p for p in run(flip(new, disc_check.exe_offset(ENTRY))))
    assert any('hook at' in p for p in run(flip(new, disc_check.exe_offset(0x8001A750))))
    assert any('routines' in p for p in run(flip(new, disc_check.exe_offset(disc_check.ROUTINES))))
    jump = bytearray(exe)  # a jump into the delay slot of the first hook
    struct.pack_into('<I', jump, disc_check.exe_offset(ENTRY), 0x08000000 | (0x8001D4E8 & 0x0FFFFFFF) >> 2)
    assert any('into a hook' in p for p in disc_check.check_exe(bytes(jump), new, writes, []))


def test_overlapping_writes(parts):
    exe, new, writes = parts['exe'], parts['built_exe'], parts['plan']['exe']
    assert any('overlaps' in p for p in disc_check.check_exe(exe, new, writes + writes[:1], []))


def test_restored_overlay(parts):
    for fid in (19995, disc_check.MENU):
        assert check(parts, archive_with(parts, {fid: parts['files'][fid]}))


def test_same_english_everywhere(parts):
    fid, (table, items, english) = next((f, p) for f, p in parts['plan']['scripts'].items() if p[2])
    data = disc_check.vm.assemble(table, items, {at: letters.encode('Hi') for at in english})
    assert any('the string is' in p for p in check(parts, archive_with(parts, {fid: repacked(parts, fid, data)})))


def test_stale_bundle(parts):
    """A preload that was left as the original, while the file it preloads is translated."""
    key, child = next((key, fid) for key, data in parts['files'].items() if 60000 <= key < 63000
                      for fid, _ in disc_check.children(data)
                      if fid in parts['files'] and parts['built'][fid] != parts['files'][fid])
    assert parts['built'][key] != parts['files'][key]
    problems = check(parts, archive_with(parts, {key: parts['files'][key]}))
    assert any(p.startswith(f'{key}: child {child}') for p in problems), problems


def test_missing_and_short_counts(parts):
    records = insert.records()
    assert disc_check.game_strings(parts['files'], parts['exe'], records, extract.scripts(parts['files'])) == []
    short = [r for r in records if r['id'] != 'exe:800103d8']
    problems = disc_check.game_strings(parts['files'], parts['exe'], short, extract.scripts(parts['files']))
    assert any('exe:800103d8' in p for p in problems) and any('expected' in p for p in problems)


def test_leftover_japanese(parts):
    keep = disc_check.retained()
    run = lambda exe: disc_check.check_japanese(exe, parts['built'], parts['plan'], keep)  # noqa: E731
    assert run(parts['built_exe']) == []
    left = bytearray(parts['built_exe'])
    at = disc_check.exe_offset(ENTRY)
    left[at:at + 6] = '消耗品'.encode('cp932')
    assert any('消耗品' in p for p in run(bytes(left)))
    reader = bytearray(parts['built_exe'])  # lui v0,0x800c; addiu a0,v0,0x4684: a reader of the blanked list
    struct.pack_into('<2I', reader, at, 0x3C02800C, 0x24440000 | disc_check.CATEGORY_LIST & 0xFFFF)
    assert any('category list' in p for p in run(bytes(reader)))


def test_duplicate_entry(parts):
    """The original overlay listed a second time before the translated one: a dict of the files would drop it."""
    data = parts['new']
    rows = disc_check.file_table(data)[:-1]
    payloads = [data[sector * bmarc.SECTOR:][:size] for _, sector, size in rows]
    ids = [fid for fid, _, _ in rows]
    ids.insert(ids.index(19995), 19995)
    payloads.insert(ids.index(19995), parts['files'][19995])
    count = len(ids) + 1
    head = data[:2] + struct.pack('<H', count) + data[4:12]
    sector = -(-(12 + 12 * count) // bmarc.SECTOR)
    table, body = bytearray(), bytearray()
    for fid, payload in zip(ids, payloads):
        table += struct.pack('<3I', fid, sector + len(body) // bmarc.SECTOR, len(payload))
        body += payload + bytes(-len(payload) % bmarc.SECTOR)
    new = head + table + bytes(12)
    new += bytes(sector * bmarc.SECTOR - len(new)) + body
    problems = check(parts, bytes(new))
    assert any('19995 is listed 2 times' in p for p in problems), problems
    assert any('file count' in p for p in problems), problems


def test_unlisted_bytes(parts):
    assert any('outside the listed files' in p for p in check(parts, parts['new'] + parts['files'][19995]))


def test_japanese_the_script_parser_does_not_see(parts):
    """Kana one per instruction operand, and a word across two operands, in a built script."""
    for fid, (data, _, items) in extract.scripts(parts['built']).items():
        x = next((x for x in items if sum(k == 'v' for k, _ in x.args) >= 7 and all(k == 'v' for k, _ in x.args)), None)
        if x:
            break
    keep = disc_check.retained()

    def run(edited):
        files = parts['built'] | {fid: repacked(parts, fid, bytes(edited))}
        return [p for p in disc_check.check_japanese(parts['built_exe'], files, parts['plan'], keep)
                if p.startswith(f'Japanese left in {fid} at ')]

    spaced_out = bytearray(data)
    for n, char in enumerate('おはようございます'[:len(x.args)]):
        struct.pack_into('<H', spaced_out, x.at + 1 + 4 * n, int.from_bytes(char.encode('cp932'), 'big'))
    assert any('おはようござい' in p for p in run(spaced_out))
    split = bytearray(data)
    split[x.at + 3:x.at + 9] = '消耗品'.encode('cp932')
    assert any('消耗品' in p for p in run(split))


@pytest.mark.parametrize('old, new, problem', [
    ('アレフ\tAlef', 'アレフ\tAlf', 'glossary Avoid: Alf'),
    ('ベルダ\tVelda', 'ベルダ\t', 'and its English'),
    ('ベルダ\tVelda', 'ベルダ\tVelda\nベルダ\tVelda', 'listed twice'),
    ('ベルダ\tVelda', 'ベルダ\tVel{@}da', 'not a plain name'),
    ('ベルダ\tVelda', 'ベルダ\tVelda@', 'not a plain name')])
def test_speaker_labels(tmp_path, monkeypatch, capsys, old, new, problem):
    """The lint step of tools/check.py reads the labels: they are no unit of their own."""
    text = units.SPEAKERS.read_text(encoding='utf-8')
    assert old in text
    changed = tmp_path / 'speakers.tsv'
    changed.write_text(text.replace(old, new, 1), encoding='utf-8')
    monkeypatch.setattr(units, 'SPEAKERS', changed)
    try:
        assert batches.check_all({}, batches.glossary(), True) == 1
        message = capsys.readouterr().out
    except ValueError as error:
        message = str(error)
    assert problem in message


def test_long_speaker_label(tmp_path, monkeypatch):
    """A speaker label is added after the unit lint: the box check of the expanded English must catch it."""
    names = units.speakers()
    first = next(iter(names))
    monkeypatch.setattr(units, 'speakers', lambda: names | {first: 'A' * 31})
    screens.export(tmp_path / 'widths.tsv')
    problems = boxes.problems(boxes.read_tsv(tmp_path / 'widths.tsv', 4),
                              boxes.read_tsv(build.ROOT / 'docs/boxes.tsv', 4), root=None)
    assert any(p.startswith('speaker:') for p in problems), problems


def test_labels_match():
    """disc_check writes the menu patch out a second time."""
    assert disc_check.LABEL_TABLES == labels.TABLES
    assert disc_check.LABEL_CODE == labels.CODE | {labels.START: (0x27B30028, 0), labels.END: (0x27B20064, 0)}
    assert (disc_check.COPY_LOOP, disc_check.LIST_HOME, disc_check.AFTER_LOOP) == \
        (labels.COPY, labels.TEXT, labels.AFTER)
    assert f'{disc_check.MENU}:{disc_check.CATEGORY_LIST:08x}' == labels.CATEGORIES
    assert bmarc.SECTOR == 2048
