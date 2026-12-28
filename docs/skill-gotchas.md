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
- `references/pipeline.md` §Checks: a disc check that compares against the unpacked cache the build copies from can't see a corrupted cache; unpack the dump anew for both.
- `references/pipeline.md` §Extract: a string right after a switch table has no NUL before it, so an aligned NUL-to-NUL walk drops the two as "not text", and a kana-pair coverage scan misses it too. Scanning the built EXE for kanji/kana runs found it.
- `references/pipeline.md` §Checks: a box gate run on the unit lint's text misses what the build adds later (speaker labels); run `boxes.py` on the fully expanded export in the one-command check.
- `scripts/jp_left.py` (`spaced_runs`): it reads 16-bit codes at even offsets only, so kana one per record in a byte-packed script at an odd offset is missed; scan `data[1:]` too (`tools/disc_check.py` does).
- `references/pipeline.md` §Checks: compare an archive's raw table (count, ids with repeats, end entry) before reading it into a dict, which drops a duplicated file.
- `references/pipeline.md` §Checks: a label can be cut by a width table in code (place names on a map: "Tave", "Main S") while the string itself fits its slot, so every text gate passes. List the calls that print part of a texture strip and compare their widths with the English.
- `references/emulator-qa.md` §Visual QA: hook the sprite the game draws while it waits for the button; it gives one shot per page at the right frame and the press that turns it. With a fixed-width font the pages can then be read back exactly (`tools/readback.py`), and reviewers only judge layout.
- `references/emulator-qa.md` §Hooks (PCSX-Redux): one `L.on_read` hook makes a run about five times slower, `L.on_exec` hooks cost next to nothing. To log a string that is copied, hook the instruction that loads its address.
- `references/emulator-qa.md` §Making long tours faster: run the tour on a copy of the built disc. The commit hook's build can't replace an image an emulator has open.
- `references/emulator-qa.md` §Debug tool: a script warped to directly can be the tail of its caller and run off its end; the emulator then hangs until the job's timeout. Check the original disc, then end the run at the last instruction.
- `scripts/pool.py`: a job that is queued again must delete its old log and marker first, or a report made meanwhile mixes an old log with deleted shots.
- `references/pipeline.md` §Width gate: grouping a string with a look-alike menu gives it that menu's width. "Back to Shop" was filed with the 96 px menus, its window had 80 px of its own. Give each window-opening routine its own group, and see each group in game in its natural window.
- `references/emulator-qa.md` §Text coverage: a waiver "copy of ID" should be checked by the tool (same source, same English, ID drawn), or it goes stale unnoticed (`tools/text_cover.py`).
- `references/translation.md` §Review: re-reviewing a chapter after minor fixes brings new minors, some asking for the wording just replaced. Apply one round, then waive with the reason.
- `scripts/vqa.py`: the verdict file takes the chunk's name, so a second round with chunk `text_00.txt` replaces the first round's `text_00.tsv` and its verdicts are gone. Give each round's chunks their own prefix.
- `references/pipeline.md` §Release. The harness repeats the recorded check after success. Include `--force` for the local ZIP or an existing version will fail the second run before any checks.
