# Debug hooks

Everything here is used by `tools/debug/` and verified by a warp or viewer run unless marked.

| Address | What |
|---|---|
| 0x80019F9C | load script `a0` (BM.BIN id - 10000), start at entry `a1`. Script op 0x65 reaches it (call at 0x80017528), as does 0x8002F434 |
| 0x8001A00C | in it, after the file is in the buffer, before the entry jump |
| 0x8001A4F0 | entry jump: `pc = u16 at base + entry*2`; entry 0 is the header length, i.e. the start of the code |
| 0x800937A6 | u16, number of the loaded script |
| `*gp`, gp+0x140 | script buffer base, u16 pc |
| 0x800185E8 | op 0x97, message: the box waits for the button inside this op |
| 0x80018464 | op 0x92 (follows 0x97 in a plain message) |

A dialogue message is `95 <end> <string>` ×N, then `97 <u32 mode>`, often followed by `92`.
Each 95 immediately calls the parser. The 97 argument is independent of N.

For the QA tour (`tools/tour.py`, `tools/menu_tour.py`), each seen working there:

| Address | What |
|---|---|
| 0x8001F040 / 0x8002188C | draw / hide sprite a0; 0x8B is the little sword under a window that waits for the button (`pages.lua`) |
| 0x8009375C, 5E, 60, 62 | u16 x, y, width, height of the message window: paper 54,38,210,42; narration strip 20,146,280,56 |
| 0x80014870, 0x80014E38 | the text routines, string in a0 (`textlog.lua`) |
| 0x80018530 | op 0x96, a choice |
| 0x80093758 + 2n | u16, script variable n (`vars.lua`); 230-237 hold where each character is, 7 = nowhere |
| 0x80093988 + 4i + 2 | u16, stock of item 6 + i; materials from 0x80093BE0 (`stress.lua`) |
| 0x800C9348, 0x800C994C (19995) | draw the town map's plate for place a0 (`places.lua`); the world map, op 0xEE (`region.lua`) |
| 0x80024428 | the card of a finished item: s6 = kind * 256 + number (`card.lua`) |
| 0x8002D3C0 | table entry a0 of the running script is drawn (`force.lua`) |
| 0x8001A094 | story flag a0, a bit at 0x800930F8; 86 is the Music Player bought (`vars.lua`, `FLAG`) |
| variable 45 | 1 while a lesson is on: 9000 and 1100 then explain a sale, 9010 the forge |
| op 0x8F 8 | the credits, at the end of the ending scripts (`jump.lua`) |

A window that holds more than its rows scrolls one row per press (the original does the same). A script that ends in
op 0x92 without a jump (2100) is the tail of its caller: entered by itself it runs into garbage and crashes the
emulator, on the original disc too.

A new game loads script 1 without 0x80019F9C, then script 2000 through it: `warp.lua` swaps that call's arguments.
A warped scene runs with a new game's flags, party and day.

## What a cold warp can't show
- Town and workshop scripts (13xx), haggling (9000), epilogues (2600) draw on what their caller loaded: entered
  straight they show placeholder bricks or nothing. `_via2090` enters them through a normal day start, then runs the
  game's own op 0x65.
- 2051-2081 (aftermath of a shop visit) come up with an empty box on a new game: the text depends on the visit.
- 9995-9999 are data loaded at 0x800D0000, not scripts. 500 and 2999 only dispatch (500 goes on to script 1000, which
  is not in BM.BIN).
- Branches that need flags or a party the new game lacks: the string viewer shows their text.
- The goods lists of 1370 (church) and 1400 (bookshop), op 0xF0: the game halts before the window opens, the original
  too, also when entered from the town map. The routine (19997, 0x800CA5D8) asks the script's table for entries these
  two files don't have. The days' own scripts 2520, 2530 and 2550 hold the working lists (`menu_tour.py doors`).

## Menus and saves
1310 (Sunday home): triangle opens the menu (stock list, shop figures, system: text speed, sound, save, load).
A save takes 2 card blocks; the game offers to make them. Gold is at 0x80093790 in RAM and at 0x2208 and 0x22B8 of a
card whose first block holds the save; an edited value loads without complaint (no checksum on it, as tested).
