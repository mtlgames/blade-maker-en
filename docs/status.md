# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 5. Engine spike and marker build (not started). Phases 0-4 passed 2026-12-28.
- **Done:** repo wired; emulator and tools in `tools/`; recon in `docs/re/`; debug tool in `tools/debug/`
  (180 scenes from a cold boot, a save written by the game and edited, string viewer; `docs/re/debug.md`);
  identity build (`tools/build.py --identity`); `ik` compressor, archive packer; script VM disassembler and
  relocating reassembler (`tools/vm.py`); all 19,730 strings (220k characters) in `script/` (`tools/extract.py`,
  `docs/re/script.md`). `tools/build.py` writes `build/blade_maker_en.cue` (no patches yet; passed smoke).
- **Next:** phase 5. Font and half-width text engine (`docs/re/font.md`), then the marker build:
  - insertion goes into `build.build()`: `vm.assemble(table, items, {offset: bytes})` for scripts, recompress
    changed files only and keep the original's header tag; fixed slots (`max`) for `exe.json` and `overlay.json`;
  - relocation is only proven statically: the marker build is its first test in the game;
  - name fields are 16 bytes and overlay slots are small (`max` in the records): they may need more room.
- **Later phases, noted now:** the graphics bundles 60000-62999 hold copies of images. On a build, run
  `tools/debug/view.py --disc <cue> --bm build/stage/tree/BM.BIN`; `scenes.tsv` presses may need more frames for
  longer text.
- **Not covered by warps:** branches that need flags or a party a new game lacks (2051-2081 show an empty box); EXE
  and overlay strings only where a menu draws them; the credits and Bad End cards (already English).
- **Open bugs:** none.
- **Not tested:** keyboard input in the emulator's window (unattended run; scripted pad input works). Movie audio not
  listened to (speech recognition before release).
- **Waiting on the user:** nothing.
