# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 7. Insert, fit, check (not started). Phases 0-6 passed by 2026-12-28.
- **Done:** repo wired; emulator and tools in `tools/`; recon in `docs/re/`; debug tool in `tools/debug/`
  (180 scenes from a cold boot, a save written by the game and edited, string viewer; `docs/re/debug.md`);
  identity build, archive packer, script VM reassembler, English engine (`docs/re/`).
  Phase 6: the whole script is in English (`script/`, 7,458 texts after joining the rows of a message:
  `tools/units.py`), 43 batches reviewed by codex and settled, the story pass of 14 chapters settled, 22 images redrawn
  at build time (`tools/gfx.py`), item labels and choice windows widened (`tools/labels.py`, `insert.widen`).
  The gate is `python -X utf8 tools/translate_check.py`.
- **Next:** phase 7. The redraws and the text already go through `tools/build.py`, and `tools/check.py` runs the lint
  and tests. Missing: a check that the patched disc differs from the original only where the build means to write
  (`romdiff.py` or a file-level comparison of `build/stage/tree` with `work/disc/tree`, BM.BIN entry by entry, the EXE
  by allowed ranges) as part of the one-command check; set phase 7's `check` to that command. `docs/polish.md` has no
  open line.
- **Text work:** `tools/batches.py fix FILE.tsv` merges `id<TAB>English` lines into `script/` after checking them;
  `batches.py lint` checks everything; `tools/consistency.py` lists Japanese lines with several English versions (the
  rest are on purpose). Any edit of `script/` makes the story verdict of its chapter stale: read the changed lines in
  the chapter file again, then `python -X utf8 tools/settle.py story "note" CHAPTER`.
- **Looking at it:** `tools/scene_shots.py SCENE` reads through a scene, `tools/menu_shots.py` shoots every menu and
  tutorial window, `tools/debug/item.lua` shows any item in the stock screen. Scenes that are subroutines (2500-2610)
  stay black when warped to directly: enter them through their caller.
- **Build:** `python -X utf8 tools/build.py`. `--markers` replaces all lines for probes; `tools/marker_check.py` leaves
  that disc at the usual path, so build again after it.
- **Not covered by warps:** branches that need flags or a party a new game lacks (2051-2081 show an empty box); EXE
  and overlay strings only where a menu draws them. No natural enemy-name window identified. Not yet seen in game: the
  name plates on the world map (9110), the leftover card 6000, the item cards. Phase 8 covers them.
- **Open bugs:** none.
- **Not tested:** keyboard input in the emulator's window (unattended run; scripted pad input works). Movie audio not
  listened to (speech recognition before release).
- **Waiting on the user:** nothing.
