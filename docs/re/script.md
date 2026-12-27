# Script and text

## Encoding (verified: decoded prologue matches the screen and RAM)
Plain Shift-JIS (cp932) mixed with ASCII directives. No custom table.

## Volume (`tools/survey.py`)
170 script files, ~992 KB unpacked; about 18,500 inline strings and 143,000 Japanese characters in `0x95` blocks, plus
some 50 runs outside them (menus, place names, shop help, memory-card messages). Ids 19000-19999 look partly like
development leftovers (guess).

## VM (verified: disassembly)
- Main loop 0x8001A200: `pc` is a u16 offset (gp+0x140) from the file base (`*gp`). One opcode byte, 0x63-0xFA; handler
  table at 0x8004DE08 (152 words).
- Operands are read by 0x8001404C(kind): kind 0 = 4 bytes (u16 value or variable number + u16 flags: bit 0 variable,
  bit 1 indirect, bit 15 constant high), kind 1 = 4 bytes (variable reference), kind 2 = u16.
- A script file starts with `u16 header length`, then `(length - 2) / 2` u16 entry-point offsets; code follows
  (file 10000: 0x0C then 0x27E, 0x2D0, ...; story files have length 2 and no entries).
- `95 <u16 end> <text>`: inline text from pc+2 to `end`, then `pc = end`. No terminator. The offset is absolute, so
  changing a string's length means fixing every absolute offset after it. **Phase 4 needs a full disassembler** that
  finds every operand holding a script offset (entry table, 0x95, jumps, calls, call tables).
- Other opcodes carry inline text too (e.g. a NUL-terminated string after 0x65 in file 10000, and after `0x68` in
  11100) (guess from bytes; the disassembler settles it).
- Error strings at 0x80010018- name VM features: CALL/CALLF/RET depth, CALLTBL, CALFTBL, string stack.

## Inline directives (seen in the data; handler 0x80014870, switch table 0x800101D8 over 0x21-0x5E)
| Code | Uses | Meaning |
|---|---|---|
| `@` | 5,484 | new line (guess) |
| `#NN` | `#10` 11,442, `#60` 2,479, `#40` 1,892, `#30` 1,855, `#70` 1,041, `#E0` 128, `#50`, `#f0` | text colour or style (guess) |
| `!0P-`, `!2P1`-`!2P4`, `!0`, `!2` | ~13,000 | portrait or speaker window (guess) |
| `%-2`, `%00`, `H2000` | few | number and variable insertion (guess) |
| `\|)` | menus | menu end (guess) |

Verify each in phase 5 with a marker build before the lint relies on it.

## EXE strings
About 170 NUL-terminated strings, ~1,100 characters: VM error messages at 0x80010000- (developer only), and names at
0x8004D6F0-0x8004F000 (monsters, characters, weapons, armour, items, materials), 32-byte records (guess: spacing).
