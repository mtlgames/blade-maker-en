# Blade Maker English translation

An unofficial English fan translation of **Blade Maker** (PlayStation, Shoeisha, 1999).

Alef has until the end of May to pay off his father's debt. Forge weapons, keep the Peacemaker in
business and see how your gear changes the lives of six adventurers.

**Playing in English** requires your own Japanese disc. The repository contains the complete translation
and build tools. The v1.0 patch is prepared locally. See [Releases](../../releases) for published patches.

**Found a bug?** [Report it](../../issues/new/choose): untranslated text, typos, overflow, crashes. Attaching a savestate
helps most.

## Translation status

| Part | Status |
|---|---|
| Dialogue, story and tutorials | English |
| Menus, item descriptions and system messages | English |
| Title, shop graphics, maps and item cards | English |
| Opening movie and credits | Already in English. Audio unchanged. |
| Name entry | Characters have fixed names. |

Tested in PCSX-Redux QA fork qa-3. [Playtest notes](docs/bugs.md) cover scenes from all 14 chapters.
Reuter's final accounts can drop zeros above 9,999 G, a formatting problem in the original code.

## Apply the v1.0 patch

Use the single raw track of [Blade Maker (Japan)](http://redump.org/discs/quicksearch/blade-maker/),
serial SLPS-01795. Keep a backup of your BIN and CUE.

| File | Bytes | CRC32 | MD5 | SHA-1 |
|---|---:|---|---|---|
| Blade Maker (Japan).bin | 108,617,712 | E3ED3B2F | `f32ed5a72718116d0a6d9aef149ead94` | `0db9a1f6720c48476866a830e754e1ee2b61b581` |
| blade_maker_en.bin | 108,662,400 | C9853CA1 | `06c8944e0a0dc11542f9cdcdc57d9f39` | `93c4f8b55937d117d634208b8f180cf786db3b29` |

Extract the ZIP next to the original BIN and run the following command with xdelta3 on your path.

```sh
xdelta3 -d -B 108617712 -s "Blade Maker (Japan).bin" Blade_Maker_EN_v1.0.xdelta blade_maker_en.bin
```

Save these three lines as `blade_maker_en.cue` next to the new BIN.

```text
FILE "blade_maker_en.bin" BINARY
  TRACK 01 MODE2/2352
    INDEX 01 00:00:00
```

Cold boot the new CUE. Savestates from other builds can restore old code or text.
Use an in-game memory card save to resume.

## What's here

| Path | What it is |
|---|---|
| `script/` | Every text block: original Japanese and English. Translation fixes go here. |
| `glossary.md` | Binding names, terms and style rules. |
| `tools/` | Python build chain: extract, insert, lint, release. |
| `tests/` | pytest suite. |
| `docs/re/` | Reverse-engineering notes. |
| `docs/decisions.md`, `docs/status.md`, `docs/status.json` | Rulings with their reasons; current progress and open bugs; each phase's check and whether it passed. |
| `docs/fonts.md` | Fonts used and their licences. |
| `AGENTS.md` | Instructions for coding agents (`CLAUDE.md` points to it). |
| `.codex/agents/`, `.opencode/agents/` | Subagent types (translator, reviewer, visual QA, playtester, graphics) for Codex and opencode; Claude Code gets them from the plugin. |

## Build your own patched disc

For a source build on Windows, install Python 3.12+, Pillow and pytest. Install mkpsxiso 2.30
(including dumpsxiso) under `tools/mkpsxiso/mkpsxiso-2.30-win64/` and armips 0.11.0 as
`tools/armips/armips.exe`. The [project instructions](AGENTS.md) include commands to fetch these tools
if you have the translate-retro-game skill.

```sh
git clone https://github.com/mtlgames/blade-maker-en
cd blade-maker-en
# copy your dump to: rom/Blade Maker (Japan).bin and rom/Blade Maker (Japan).cue
python -X utf8 tools/check.py
```

This runs tests and text checks, builds `build/blade_maker_en.cue` and `build/blade_maker_en.bin`,
and verifies the differences against the original disc.

## Support

If you enjoy this translation, you can support my work on Ko-fi:

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/minhnhattonthat)

## Licence

Tools and English translation: MIT. The original Japanese text in `script/` is Shoeisha's and is included only so
the translation can be checked against it. Blade Maker is (c) Shoeisha; this project is not affiliated with them.
Do not share patched discs.

Translation and tools by Minh-Nhat Ton-That's localization project with extensive AI assistance
from Claude by Anthropic and OpenAI Codex. See [font credits](docs/fonts.md). Corrections are welcome.
