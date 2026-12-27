# Blade Maker English translation

Unofficial English fan translation of **Blade Maker** (PlayStation, Shoeisha, 1999): the source text and tools that
build the patch.

**Just want to play?** The translation isn't finished yet. Patches will appear under [Releases](../../releases). This
repository holds no game data you can play; you need your own dump of the Japanese game.

**Found a bug?** [Report it](../../issues/new/choose): untranslated text, typos, overflow, crashes. Attaching a savestate
helps most.

## Translation status

| Part | Status |
|---|---|
| Dialogue / story | Not started |
| Menus, items, system messages | Not started |
| Title screen, logos, graphics with text | Not started |

Current progress: [docs/status.md](docs/status.md).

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

Needs Python 3.12+ and your own dump of the Japanese game.

```sh
git clone https://github.com/mtlgames/blade-maker-en
cd blade-maker-en
# copy your dump to: rom/Blade Maker (Japan).bin and rom/Blade Maker (Japan).cue
#   (.bin: 108617712 bytes, SHA-1 0db9a1f6720c48476866a830e754e1ee2b61b581,
#    MD5 f32ed5a72718116d0a6d9aef149ead94; the build refuses any other dump, see rom.sha1)
python -X utf8 tools/check.py                          # tests + text lint
```

## Support

If you enjoy this translation, you can support my work on Ko-fi:

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/minhnhattonthat)

## Licence

Tools and English translation: MIT. The original Japanese text in `script/` is Shoeisha's and is included only so
the translation can be checked against it. Blade Maker is (c) Shoeisha; this project is not affiliated with them.
Do not share patched discs.

The translation was made with extensive AI assistance (Claude by Anthropic). Corrections are very welcome.
