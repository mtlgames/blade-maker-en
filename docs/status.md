# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 6. Translate (not started). Phases 0-5 passed 2026-12-28.
- **Done:** repo wired; emulator and tools in `tools/`; recon in `docs/re/`; debug tool in `tools/debug/`
  (180 scenes from a cold boot, a save written by the game and edited, string viewer; `docs/re/debug.md`);
  identity build (`tools/build.py --identity`); `ik` compressor, archive packer; script VM disassembler and
  relocating reassembler (`tools/vm.py`); all 19,730 strings (220k characters) in `script/` (`tools/extract.py`,
  `docs/re/script.md`). English engine and insertion in `tools/asm/letters.asm`, `tools/letters.py`,
  `tools/insert.py`. The marker disc in `build/blade_maker_en.cue` passed cold smoke, ASCII, relocation
  and the width gate (`python -X utf8 tools/marker_check.py`, 19,730 IDs, nine bundle copies, 43 box groups).
- **Next:** phase 6. Read `docs/re/widths.md`, `docs/boxes.tsv`, `docs/re/font.md`, `glossary.md`
  and `docs/decisions.md`. Build the batch tools and fit lint before dispatching translators. Use per-entry
  tutorial limits, exact overlay grids, word wrapping and queue limits. The brace encoding is in
  `insert.english`. Preserve ctx outside the translation. Run the graphics redraws, independent reviews
  and story pass too. Update phase 6's check to cover all those gates before marking it passed.
- **Build:** `python -X utf8 tools/build.py` uses en with JP fallback. `--markers` replaces all lines for
  probes. `bmarc.bundles` propagates duplicate files. Use `tools/debug/view.py ID --disc <cue> --bm
  build/stage/tree/BM.BIN` with original IDs. Longer text can change input timing.
- **Not covered by warps:** branches that need flags or a party a new game lacks (2051-2081 show an empty box); EXE
  and overlay strings only where a menu draws them. Enemy names and a furnishing were forced into list
  fields for measurement. No natural enemy-name window identified. Verify conditional fields, especially
  the shop and recipe sprite cuts, in phase 8. Credits and Bad End cards are already English.
- **Open bugs:** none.
- **Not tested:** keyboard input in the emulator's window (unattended run; scripted pad input works). Movie audio not
  listened to (speech recognition before release).
- **Waiting on the user:** nothing.
