"""Japanese stored one character per record, which a scan for contiguous runs can't see.

Copied from the translate-retro-game skill (scripts/jp_left.py, spaced_runs), so a clone checks without the skill.
"""
import array
import re
import sys

JP = re.compile("[ぁ-ヿ一-鿿]")
KANA = re.compile("[ぁ-ヿ]")


def _kinds():
    """For each 16-bit code: 1 for kana, common kanji and dialogue punctuation, else 0."""
    kinds = bytearray(0x10000)
    for lead in range(0x88, 0x98):
        for trail in range(0x40, 0xFD):
            kinds[lead << 8 | trail] = trail != 0x7F
    for c in (0x8141, 0x8142, 0x8148, 0x8149, 0x8158, 0x815B, 0x8175, 0x8176):
        kinds[c] = 1
    for c in (*range(0x829F, 0x82F2), *range(0x8340, 0x8397)):
        kinds[c] = c != 0x837F
    return bytes(kinds)


KINDS = _kinds()


def runs(data, n=6):
    """[(offset, gap in bytes, text)]: n or more little-endian cp932 codes at one even gap of 4-32 bytes, half or more
    of them kana."""
    words = array.array("H", bytes(data[:len(data) & ~1]))
    if sys.byteorder == "big":
        words.byteswap()
    kinds, rx, hits = bytes(map(KINDS.__getitem__, words)), re.compile(rb"[\1]{%d,}" % n), []
    for gap in range(2, 17):
        for col in range(gap):
            for m in rx.finditer(kinds[col::gap]):
                at, end = col + m.start() * gap, col + m.end() * gap
                codes = words[at:end:gap]
                if len(set(codes)) < 4 or list(codes) == sorted(codes):  # in code order: a kana table
                    continue
                if all(w >> 8 == 0x80 for w in words[at + 1:end:gap]):  # low halves of PS1 pointers (0x8008836C)
                    continue
                text = b"".join(c.to_bytes(2, "big") for c in codes).decode("cp932", "replace")
                if len(KANA.findall(text)) * 2 >= len(JP.findall(text)):
                    hits.append((at * 2, gap * 2, text))
    out, seen = [], set()
    for off, gap, text in sorted(hits, key=lambda h: (-len(h[2]), h[1])):  # a line also shows at twice its gap
        at = range(off, off + gap * len(text), gap)
        if not seen.issuperset(at):
            seen.update(at)
            out.append((off, gap, text))
    return sorted(out)
