# Skill gotchas

One line each: the skill file it belongs in, then the fact.

- `references/setup.md`: `emu.py --selfcheck` boots at least twice, and each boot queues for a machine-wide slot; with other projects running it took over 10 minutes. Start it in the background from the outset.
- `references/emulator-qa.md`: on PCSX-Redux `L.dump_ram` with a path relative to the repo writes nothing and raises no error; prefix it with `OUT`.
- `references/setup.md`: `--selfcheck` prints `SMOKE FAIL` when frame 900 lands on a black intro frame, then retries by itself up to frame 3924. Judge it by the last line and the exit code.
