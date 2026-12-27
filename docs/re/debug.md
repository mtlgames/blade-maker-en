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

A dialogue message is `95 <end> <string>` ×N, then `97 <u32 N>`, then `92`; the usual three strings are the speaker or
window directive, the colour (`#30`) and the text.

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

## Menus and saves
1310 (Sunday home): triangle opens the menu (stock list, shop figures, system: text speed, sound, save, load).
A save takes 2 card blocks; the game offers to make them. Gold is at 0x80093790 in RAM and at 0x2208 and 0x22B8 of a
card whose first block holds the save; an edited value loads without complaint (no checksum on it, as tested).
