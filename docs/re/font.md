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
- Text is fixed-width, about 12 px per character (guess from screenshots; measure in phase 5).

English plan (guess, decide in phase 5): half-width or proportional ASCII glyphs replacing the kanji area, with a hook
in 0x80014870 (ASCII is currently directives only) and in the advance calculation.
