# Skill gotchas

One line each: the skill file it belongs in, then the fact.

- `references/setup.md`: `emu.py --selfcheck` boots at least twice, and each boot queues for a machine-wide slot; with other projects running it took over 10 minutes. Start it in the background from the outset.
- `references/emulator-qa.md`: on PCSX-Redux `L.dump_ram` with a path relative to the repo writes nothing and raises no error; prefix it with `OUT`.
- `references/emulator-qa.md`: `emu.py --var` refuses driver global names (`KEYS`); a warp's own input needs another name, and reaches the pad from Lua with `L.press`.
- `references/emulator-qa.md`: `scene_states.py` uses the scene name as a folder name, so it must be a legal Windows file name (no `>`).
- `references/setup.md`: `--selfcheck` prints `SMOKE FAIL` when frame 900 lands on a black intro frame, then retries by itself up to frame 3924. Judge it by the last line and the exit code.
