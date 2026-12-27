# Font

The game's own 1-bit font in the EXE (no BIOS kanji calls found). Verified: rendering the glyph block shows the
symbol, full-width Latin and kana set in Shift-JIS order.

- Glyph: 26 bytes = 13 rows of 16 bits, high byte first, bit 15 leftmost.
- Lookup 0x8001D4E4(sjis) returns the glyph address, from three range tables of `(u16 first code, u16 glyph index)`:

| Codes | Glyph base | Range table |
|---|---|---|
| 0x8140-0x853F (symbols, Latin, kana) | 0x8004F22C | 0x8007ACD4 |
| 0x889F-0x989E (level 1 kanji) | 0x80052764 | 0x8007AD6C |
| 0x989F- (level 2 kanji) | 0x80065488 | 0x8007ADEC |

- Drawing: 0x8001C7D0(sjis) looks the glyph up, 0x8001D69C expands it to 4bpp (13 rows) and it is uploaded to a VRAM
  cache cell; the text routine 0x80014870 queues one 8-byte record per character (ring at 0x80092A48).
- Op 95 queues immediately (0x800184CC -> 0x8001A45C -> 0x80014870). The reader advances 14 px at
  0x8001A730, with a 128-record ring masked by 0x7f. Message lines scroll and the last glyph sets a break bit.
  Menu strings also reach the lookup through 0x80014E38 or 0x8001D39C. A menu tile is 16 px.

## English (verified on a cold interpreter boot, tools/marker_check.py)

Each two printable ASCII letters occupy one original cell. For zero-based glyphs a,b (space = 0, tilde = 94,
pad = 95) encode `A0 + floor(a/2), 40h + (a mod 2)*96 + b`. No zero byte, no clash with the directive parser
or original two-byte leads. The first letter cannot be a pad. Only an odd run ends in 9F or FF.

`tools/asm/letters.asm` intercepts the common lookup, draws both letters into one reusable 26-byte glyph
at 0x80079FE0, then leaves expansion, colour, texture uploads and GPU queues alone. Payload 0x80079E00
and 96×16 font 0x8007A000..0x8007A5FF occupy unused level-2 glyphs beyond E7FC. No extracted text uses
that end of the font. Half-cell spacing is 7 px and ink is at most 5 px wide. In dialogue, the advance hook
reads the current ring entry and moves 7 instead of 14 on a padded pair. Menu sprite grids remain rigid.
Account for an extra letter of space per odd run in a grid. Numbers inserted by the game use original glyphs.

Check `work/qa/shots/width/ascii1.png`, `ascii2.png` (including double space, colour after Odd, last row
ending mid-cell), and `scroll.png`. The test script uses ordinary ops in the prologue host, and covers all
nine choice widths. The live menu, save, craft, sale and stock shots are in sibling directories.
