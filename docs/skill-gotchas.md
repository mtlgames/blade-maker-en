# Skill gotchas

One line each: the skill file it belongs in, then the fact.

- `references/setup.md`: `emu.py --selfcheck` boots at least twice, and each boot queues for a machine-wide slot; with other projects running it took over 10 minutes. Start it in the background from the outset.
- `references/emulator-qa.md`: on PCSX-Redux `L.dump_ram` with a path relative to the repo writes nothing and raises no error; prefix it with `OUT`.
- `references/emulator-qa.md`: `emu.py --var` refuses driver global names (`KEYS`); a warp's own input needs another name, and reaches the pad from Lua with `L.press`.
- `references/emulator-qa.md`: `scene_states.py` uses the scene name as a folder name, so it must be a legal Windows file name (no `>`).
- `references/pipeline.md`: a script VM can hold strings reached by entry number (header offset table, length = next offset) besides its inline text opcode; a scan of the text opcode alone missed 335. Decode whole files and prove no kana is left outside the strings.
- `references/setup.md`: `--selfcheck` prints `SMOKE FAIL` when frame 900 lands on a black intro frame, then retries by itself up to frame 3924. Judge it by the last line and the exit code.
- `references/platform-ps1.md`: preload bundles can contain compressed script copies too. A pristine menu on a marker build identified nine copies that bypassed the standalone files.
- `references/platform-ps1.md`: fixed-count stack copies can pass a literal end pointer to the renderer. Even shortening an overlay string froze the game on the first padding NUL. Preserve exact lengths and sprite cuts.
- `references/pipeline.md`: an apparent line-count operand can be a display mode. Trace when a text opcode actually queues its bytes before grouping messages.
- `references/translation.md`: review reports are visible as empty files while the review agent runs; a fix agent sent too early reads "no findings". Dispatch on a done-marker written after the report, not on the file.
- `references/translation.md`: translators working side by side word repeated lines differently; list the same Japanese with several English versions after the merge (`tools/consistency.py`) and settle them before the reviews.
- `references/translation.md`: a story reviewer sees a menu label without its screen and can "fix" it into nonsense ("No sales" in an empty best-seller row became "No such item"). Look at the screen before taking a finding on a label.
- `references/translation.md`: a settle script that appends `fixed` after regenerating the chapters passes text nobody reviewed. Stamp each report with the digest of its prompt, and take a story verdict only while today's chapter gives the same digest.
- `references/translation.md`: compare each Critical/Important finding's line with the reviewed pairs file before calling a batch settled: two reports flagged the same joke, the fix agent skipped it and the verdict still said `fixed`.
- `references/graphics.md`: a test that looks for original ink joined across the edge of a clear rect found a stray column of an old letter that a zoomed look had passed.
- `references/graphics.md`: item art can carry misspelt English that contradicts the glossary; the sheet's own letters are enough to correct it.
- `references/translation.md` §Review: a later review pass can ask for the wording an earlier pass rejected (twice here), and the line has changed, so no hash sees it. Before applying a story finding, grep its id in the batch reports; settle a real contradiction with a ruling the reviewer is shown.
- `references/translation.md`: an item name drawn by a variable can be plural ("Gauntlets is complete!"). Ban a singular verb after it as well as a/an before it; the check (`AGREES` in `tools/textformat.py`) found four more lines than the reviewer.
