# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 1. Research and recon (not started). Phase 0 passed 2026-12-28. No build yet.
- **Done:** repo wired (hook, checks, dump hash); PCSX-Redux QA fork, BIOS, mkpsxiso, armips and xdelta3 in `tools/`; the original boots, takes pad input and runs Lua hooks (`emu.py --selfcheck`).
- **Next:** phase 1. Starting facts:
  - The disc unpacks to 5 files: `SLPS_017.95` (EXE, loads at 0x80010000, entry 0x80033118), `BM.BIN` (21 MB, starts with what looks like a table of 3-word entries: guess, not decoded), `BMK_10.STR` (34 MB movie, plays at boot: guess), `DUMMY.WAV` (42 MB, probably padding: guess), `SYSTEM.CNF`.
  - The title logo ("Alef's Blademaker Arms Shop"), PUSH START BUTTON and START / CONTINUE / OPTION are already English, except a small ブレードメーカー under the logo (graphics text: goes in the phase 1 survey). START opens a Japanese prompt asking whether to begin from the prologue or from day 2 (seen around frame 3100 when pressing start at frames 1500, 1906, 2312 and 2718).
  - No earlier English patch turned up in one web search; phase 1 should look again (Japanese title ブレードメーカー; that search used the misspelling ブレイドメーカー).
- **Open bugs:** none.
- **Not tested:** keyboard input in the emulator's window (unattended run; scripted pad input works).
- **Waiting on the user:** nothing.
