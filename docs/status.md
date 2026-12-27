# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 4. Extract (not started). Phases 0, 1, 2 and 3 passed 2026-12-28.
- **Done:** repo wired; emulator and tools in `tools/`; recon in `docs/re/`; debug tool in `tools/debug/`
  (180 scenes from a cold boot, a save written by the game and edited, string viewer; `docs/re/debug.md`);
  identity build (`tools/build.py --identity`, byte-identical), `ik` compressor (`bmlz.compress`), archive packer
  (`bmarc.pack`). `tools/build.py` writes `build/blade_maker_en.cue` (no patches yet; passed smoke).
- **Next:** phase 4, extract every string to `script/` with a byte-exact roundtrip test: a full VM disassembler
  (absolute u16 offsets must be relocated), then the EXE and data-file (19995-19999) strings.
- **Later phases, noted now:** insertion goes into `build.build()` (recompress changed files only, keep the
  original's header tag); the graphics bundles 60000-62999 hold copies of images. On a build, run
  `tools/debug/view.py --disc <cue> --bm build/stage/tree/BM.BIN`; `view.py` and `survey.py` read the 0x95 strings
  only, and `scenes.tsv` presses may need more frames for longer text.
- **Not covered by warps:** branches that need flags or a party a new game lacks (2051-2081 show an empty box); EXE
  and data-file (19995-19999) strings only where a menu draws them; the credits and Bad End cards (already English).
- **Open bugs:** none.
- **Not tested:** keyboard input in the emulator's window (unattended run; scripted pad input works). Movie audio not
  listened to (speech recognition before release).
- **Waiting on the user:** nothing.
