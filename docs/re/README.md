# Reverse-engineering notes

One file per subsystem. Every finding says how far it is proven, so a later session doesn't build on a guess:

- **verified** - and how: a decoded known string, a corrupt-and-boot test, a breakpoint hit on the drawing path, a
  passing roundtrip test. Name the test or savestate.
- **guess** - and why it seems likely. Promote it to verified before code depends on it.

Addresses are for the dump in `rom.sha1`. `python -X utf8 tools/d.py ADDR [COUNT]` disassembles the EXE
(`tools/d.py xref ADDR` finds references); `tools/survey.py` counts the text; `tools/tim.py sheets work/sweep` renders
every image.

| File | Covers | State |
|---|---|---|
| [disc.md](disc.md) | disc files, the BM.BIN archive, the LZ, load addresses, free space | verified unless marked |
| [script.md](script.md) | text encoding, script VM, pointers, control codes, EXE strings | VM and relocation tested on the marker disc |
| [debug.md](debug.md) | script loader and message op hooks used by the warp and the string viewer | verified |
| [font.md](font.md) | glyph format and drawing path | both paths verified in the interpreter |
| [widths.md](widths.md) | measured fields and marker tour | shots and width gate in tools/marker_check.py |
| [graphics.md](graphics.md) | the graphics-text survey (every tile-drawn Japanese element) | static sweep done; in-game check in phase 8 |
