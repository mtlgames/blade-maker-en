# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 3. Identity build (not started). Phases 0, 1 and 2 passed 2026-12-28. No build yet.
- **Done:** repo wired; emulator and tools in `tools/`; recon in `docs/re/`; debug tool in `tools/debug/`
  (180 scenes from a cold boot, a save written by the game and edited, string viewer; `docs/re/debug.md`).
- **Next:** phase 3, unpack and repack the disc byte-identical (mkpsxiso in `tools/`, layout `work/disc/layout.xml`),
  as a test; `tools/build.py` checks the dump against `rom.sha1` first.
- **Later phases, noted now:** phase 3/7 needs an `ik` compressor; phase 4 needs a full VM disassembler (absolute u16
  offsets must be relocated); the graphics bundles 60000-62999 hold copies of images. On a build, run
  `tools/debug/view.py --disc <cue> --bm <built BM.BIN>`; `view.py` and `survey.py` read the 0x95 strings only, and
  `scenes.tsv` presses may need more frames for longer text.
- **Not covered by warps:** branches that need flags or a party a new game lacks (2051-2081 show an empty box); EXE
  and data-file (19995-19999) strings only where a menu draws them; the credits and Bad End cards (already English).
- **Open bugs:** none.
- **Not tested:** keyboard input in the emulator's window (unattended run; scripted pad input works). Movie audio not
  listened to (speech recognition before release).
- **Waiting on the user:** nothing.
