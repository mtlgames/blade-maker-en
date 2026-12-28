# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 9. Release complete. Phases 0–9 passed on 2026-12-28.
- **Done:** repo wired; emulator and tools in `tools/`; recon in `docs/re/`; debug tool in `tools/debug/`
  (180 scenes from a cold boot, a save written by the game and edited, string viewer; `docs/re/debug.md`);
  identity build, archive packer, script VM reassembler, English engine (`docs/re/`).
  Phase 6: the whole script is in English (`script/`), reviewed by codex and settled, 22 images redrawn at build time
  (`tools/gfx.py`), item labels and choice windows widened (`tools/labels.py`, `insert.widen`). Gate:
  `tools/translate_check.py`.
  Phase 7: `tools/check.py` builds the disc and compares it with the dump (`tools/disc_check.py`). A new kind of write
  must be added to `disc_check.py` or the check fails; a change of `letters.asm` or `labels.py` must be written there a
  second time. A kept Japanese byte run needs a row with its reason in `docs/jp_left.tsv`.
  Phase 8: `tools/qa_check.py` is the gate. It wants tours made on the very disc in `build/`, all messages read back
  letter by letter, the map plates centred, every string shown or waived with a reason (`docs/text_unshown.tsv`), and
  a current codex verdict for every sheet.
- **Release 1.0** is published as GitHub release `v1.0` (D16): `Blade_Maker_EN_v1.0.zip` (xdelta plus README).
  `python -X utf8 tools/release.py --version 1.0 --force` passed in 3m30s. All 68 tests passed.
  PCSX-Redux booted `build/blade_maker_en.cue` to the title menu. The BIN SHA-1 is
  `93c4f8b55937d117d634208b8f180cf786db3b29`. The clean patch round trip reproduced it byte for byte.
  The audit and ZIP read-back passed. All 556 visual sheets and 14 story chapters passed with no stale scenes.
  Four frames are in `docs/screenshots/`. See `docs/bugs.md` for 118 turns across 14 chapter samples.
- **Next:** player bug reports. After the release `clean.py` freed the disk: rebuildable and downloadable files
  (disc tree, tools, frames) may be missing; restore them with the commands in `AGENTS.md`.
  A changed BIN requires fresh playtests and updated checksums as well as the tours below.
- **QA after any change of the build:** every English tour run is tied to the whole disc, so one changed letter means
  all of them again: `tools/tour.py run`, then `tools/menu_tour.py` (both in the background, on a copy in
  `work/qa/disc`; about half an hour when the emulator slots are free). Sheets whose pixels stay the same keep their
  verdict. The rest: `qa_gate.py init work/qa/manifest.tsv work/qa/tour --glob "*.png" --exclude "run/*" --build
  build/blade_maker_en.bin`, `qa_gate.py todo`, then `vqa.py codex` with `docs/visual-qa-brief.md`: scene sheets
  (`frames/`) with `--jp work/qa/tour_jp`, all others without it. Give each round's chunks a new name: the verdict file
  takes the chunk's name and replaces an older one. If `vqa.py` stands still with all answers in `work/qa/vqa_raw`, one
  codex process hangs: stop the run and send that chunk again. So collect edits, and tour once.
- **Text work:** `tools/batches.py fix FILE.tsv` merges `id<TAB>English` lines into `script/` after checking them
  (write the file with LF ends); `batches.py lint` checks everything; `tools/consistency.py` lists Japanese lines with
  several English versions (the rest are on purpose).
- **Reviews:** any edit of `script/`, the glossary, the style reference, the synopsis or the story brief makes the
  story reviews it touches stale, and the phase 6 gate fails until codex has read those chapters again:
  `tools/reviews.py story` (only stale chapters run), then `tools/settle.py story`. The verdict is the reviewer's own;
  nothing marks a chapter `fixed` by hand. Fix each Critical and Important; one that is wrong goes into
  `docs/review-rejected.tsv` with its reason and the chapter is reviewed again. Minor findings land in
  `docs/polish.md` (`tools/settle.py minors`): edit the line, or `tools/settle.py waive FILE` with a reason. Each
  re-review brings new minors, some against wording an earlier one asked for: waive those. Before applying a story
  finding, grep its id in `docs/polish.md` and `work/review/reports/`.
- **Looking at it:** `tools/scene_shots.py SCENE` reads through a scene, `tools/menu_shots.py` shoots every menu and
  tutorial window, `tools/menu_tour.py GROUP` plays one group of menus in both languages (`work/qa/menus/`). Scenes that
  are subroutines stay black or show a brick square when warped to directly: enter them as `<scene>_via2090`.
- **Build:** `python -X utf8 tools/build.py`. `--markers` replaces all lines for probes; `tools/marker_check.py` leaves
  that disc at the usual path, so build again after it.
- **Not seen in game:** enemy names (no window shows them), 14 lines of goods lists the game itself never opens, 41
  strings that are copies of seen ones, the developers' error texts. `docs/text_unshown.tsv` has each with its reason.
- **Open bugs:** none of ours. Original bug, kept: amounts over 9,999 G in Reuter's final accounts can lose zeros (D14).
- **Coverage limits** include keyboard input, continuous play through every branch and normal arrival at the end of
  Velda's isolated advice routine (same stop on the Japanese warp). Scripted pad input works. The opening movie
  plays to its end. Automated speech detection found no speech in the 96.75 s audio track.
- **Waiting on the user:** not blocking: should D14 be fixed (one character in two strings, then a new tour)?
