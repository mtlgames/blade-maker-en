# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 2. Debug tool (not started). Phases 0 and 1 passed 2026-12-28. No build yet.
- **Done:** repo wired; emulator and tools in `tools/`; recon in `docs/re/` (archive, LZ decoder, script VM basics,
  font, graphics-text survey).
- **Next:** phase 2, warp to any scene from a cold boot. Starting points:
  - The new-game route reaches the prologue: title START, then circle at the "prologue or day 2?" prompt
    (`tools/routes/boot.txt` drives the title; add circle presses).
  - Script files are loaded by id: loader 0x8001E864, `a0 + a1` = BM.BIN id, scripts at 0x800E2000. Overriding
    `a1` in an exec hook when 12000 loads is the likely warp (`tools/debug/loads.lua` logs every load; `--debugger`).
  - The VM reads its pc at gp+0x140 and base at gp+0 (`docs/re/script.md`), so a hook can also jump inside a file.
- **Later phases, noted now:** phase 3/7 needs an `ik` compressor; phase 4 needs a full VM disassembler (absolute u16
  offsets must be relocated); the graphics bundles 60000-62999 hold copies of images.
- **Open bugs:** none.
- **Not tested:** keyboard input in the emulator's window (unattended run; scripted pad input works). Movie audio not
  listened to (speech recognition before release).
- **Waiting on the user:** nothing.
