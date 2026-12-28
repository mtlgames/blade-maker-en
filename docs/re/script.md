# Script and text

## Encoding (verified: decoded prologue matches the screen and RAM)
Plain Shift-JIS (cp932) mixed with ASCII directives. No custom table. Every string roundtrips through cp932.

## Where the text is (verified: `tools/extract.py --check`; no kana left outside these)
| Source | What | Strings | `script/` |
|---|---|---|---|
| BM.BIN 10000-19994 (165 script files) | dialogue, menus, shop help, place names, item descriptions (19990) | ~19,500 | `<file>.json` |
| EXE | 40 enemy, 70 character/item, 40 material names; developer error messages | 177 | `exe.json` |
| BM.BIN 19995-19999 (code overlays, load at 0x800C4428; 19999 holds the movie path) | workshop recipe screen, 2 other menu strings | 8 | `overlay.json` |

Id: `<file>:<offset of the string's instruction>` (entry-indexed strings: of the string itself), `exe:<address>`,
`<overlay file>:<address>`. Not extracted: strings with no two-byte character (directives only).

## VM (verified: all 165 files decode, reassemble byte for byte, and keep their shape when every string grows)
- Main loop 0x8001A200: `pc` is a u16 offset (gp+0x140) from the file base (`*gp`). One opcode byte, 0x63-0xFA; handler
  table at 0x8004DE08 (0x8001B030 = invalid opcode).
- Operands are read by 0x8001404C(kind): kind 0 = 4 bytes (u16 value or variable number + u16 flags: bit 0 variable,
  bit 1 indirect, bit 15 constant; no flag = constant), kind 1 = 4 bytes (variable reference), kind 2 = u16.
- **Layout of every opcode: `SPEC` and `_variants` in `tools/vm.py`.** Variable-length ones: 0x96 (choice: 3 values,
  variable, one u16 target per choice), 0xAE (jump table), 0xAF (call table), 0xB7 (call-file table of u16 pairs),
  0xAB, 0xC0, 0xD4 (sub-opcode byte).
- File: `u16 header length`, then u16 entry offsets; the header length itself is entry 0. The entries cut the file into
  blocks: code, a string (read by entry number: text runs to the next entry; table accessor 0x8002D3xx), or u16 number
  lists (shop stock in 12520/12530). Code and strings alternate.
- Every offset is absolute in the file: entry table, jump/call targets, jump tables, the end of an inline string.
  `vm.assemble` rewrites them all. Offsets are u16: a script must stay under 64 KB.
- `95 <u16 end> <text>`: inline text from pc+2 to `end`, then `pc = end`. `D6 v v <u16 end> <text>` (unused).
- `97 <u32 mode>` handles the queued message, `92` waits. Every 95 adds to the queue before 97.
  Mode 3 occurs with two to eighteen strings. 12090 shows the whole run, including the speaker.
- Relocated strings exercised on the marker disc. See [widths.md](widths.md).

## Inline directives (seen in the data; handler 0x80014870, switch table 0x800101D8 over 0x21-0x5E)
| Code | Uses | Meaning |
|---|---|---|
| `@` | 5,500 | new line |
| `#NN` | `#10` 11,645, `#60` 2,479, `#40` 1,892, `#30` 1,857, `#70` 1,057, `#E0` 128, `#f0` 46, `#50` | text colour |
| `!0P-`, `!2P1`-`!2P4`, `!0`, `!2` | ~11,000 | speed and speaker controls |
| `%-2`, `%00`, `%Z4`, `H2000`, `I0`/`D0` | few | number formatting and variable insertion |

Verified in the marker build and disassembly: @ sets the break bit on the preceding glyph (0x80014C34).
So an @ at the start of a string is lost (seen in scene 2000): `units.expand` puts it at the end of the earlier one.
`#` selects colour, ! speed (0x800149A0, used as zero speed for speaker lines), P passes an index or -1
to 0x80020410. Preserve the P commands and their position. A semicolon sets the continuation flag
at gp+119. % sets number format, H displays a variable, I inserts a name and D the corresponding days.
Keep numeric arguments intact. Treat the complete raw directives as units, see `tools/insert.py`.

Rows and variables (phase 8, seen on screen):
- Every string starts a new row. `;` at its end joins it to the next one, and so does a last `%00`: a line that ends in
  a number needs an `@` after it when another string follows (10000:0398 lacked it).
- `I0`-`I5` and `D0`-`D5` read the smiths' order slots at 0x8009B8D8 (item, count; 4 bytes each). A name looked up in
  an empty slot (0xFFFF) hangs the game, in the original too: `tour.ORDERS` fills them for the string viewer.
- Script text outside messages (menus, memory card, tutorial windows, shop lists) is a table entry, counted from 1 and
  looked up by 0x8002D3C0. `tools/debug/force.lua` puts any entry into a window the game opens by itself.

## EXE strings (verified: table strides; `tools/extract.py` asserts the zero padding)
| Table | First | Records | Record | Name (with NUL) |
|---|---|---|---|---|
| enemies | 0x8004D5E0 | 40 | 34 | 17 |
| characters, weapons, armour, items | 0x8004E524 | 70 | 32 | 17 |
| materials | 0x8004EDE4 | 40 | 24 | 17 |

So a name is at most 16 bytes until phase 5 finds more room. Developer messages (VM asserts): 0x80010000-0x80010540,
0x80092508, 0x80092558. `FONT` glyph data and two u16 tables (0x8007AF92, 0x8007B7F2) look like kana and are not text.
