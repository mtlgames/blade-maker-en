# Decisions

The user's rulings on scope, style and trade-offs, newest last. Read before asking the user anything; if a later
decision replaces one, mark the old one "replaced by D<n>" instead of deleting it. Binding term spellings live in
`glossary.md`; this file holds the why.

D1-D8 come from the owner's standing answers for unattended runs.

| # | Date | Question | Options offered | Decision and reason |
|---|---|---|---|---|
| D1 | 2026-12-28 | Honorifics and name order | keep (-san), drop; JP or Western order | Keep honorifics; Western order (given name first) |
| D2 | 2026-12-28 | Romanization source for names | official, earlier patch, Hepburn | Official English names where they exist, else an earlier fan patch, else Hepburn without macrons |
| D3 | 2026-12-28 | Credits | stay Japanese, translate | English |
| D4 | 2026-12-28 | Abbreviations | engine work first (default), abbreviate | Skill default: full names and terms, engine work before shortening |
| D5 | 2026-12-28 | Graphics text left in Japanese | none (default), list | Translate all of it (titles, menus, banners, cards); the Japanese logo stays only if it has no official English version |
| D6 | 2026-12-28 | Specs and plans | need approval, pre-approved | Pre-approved: go through every checkpoint without asking |
| D7 | 2026-12-28 | Review agent | claude, codex, opencode, antigravity | codex |
| D8 | 2026-12-28 | Publishing | - | Push to main; never `gh release create`, never change the repo's visibility. The run ends at a verified release zip. Replaced by D16 for v1.0 |

Decided by the agent under D6 (the owner may overrule them):

| # | Date | Question | Options | Decision and reason |
|---|---|---|---|---|
| D9 | 2026-12-28 | Misspelt English in the game's own art (Siranui, Red Spinnel, Misril, Meteor Robe...) | keep the art's spelling, correct it | Correct it in the text and in the art alike (tools/gfx.py), so the name on a card matches the menu |
| D10 | 2026-12-28 | Aroa's お兄ちゃん | brother's name, "big brother", Onii-chan | Onii-chan / Onee-chan, following D1 |
| D11 | 2026-12-28 | Speech of the Tower (汝) | "thou", plain formal English | Plain formal English; "thou" reads as parody in short boxes |
| D12 | 2026-12-28 | 人 after a number of customers on the balance sheets | "people", nothing | Nothing: the label already says Customers |
| D13 | 2026-12-28 | One line (12600:2206) gives the debt as 1,000,000 G | keep, correct | 300,000 G, as every other line and the game's own ledger say |
| D14 | 2026-12-28 | Reuter's final accounts (10000:0398 and the line after) print amounts over 9,999 G in two parts with `%04`, which pads nothing (the parser at 0x8001595C knows only `+`, `-` and `Z`): 100,005 G reads "105 G", in the original too. Read from the code, not seen | keep, `%Z4` as the shop lists have it | Kept as in the original for now; the fix is one character in two strings |
| D15 | 2026-12-28 | First local patch version | 0.9, 1.0 | 1.0 for the complete translation. The phase check uses `--force` so the harness can repeat it with the same local filenames. D8 still applies. |

Decided by the owner after the unattended run:

| # | Date | Question | Options | Decision and reason |
|---|---|---|---|---|
| D16 | 2026-12-28 | Publish v1.0 | - | The owner asked to publish the game and then clean up: repo public, GitHub release v1.0 with the verified zip. Later releases again need the owner's word |
