# Blade Maker English patch v{VERSION}

This unofficial fan translation is for the Japanese PlayStation game **Blade Maker** (SLPS-01795).
You need your own dump of the game. Please distribute only the patch. Do not share patched discs.

## Apply the patch

1. Extract the ZIP. Keep the original BIN and CUE together and make a backup.
2. Use the single raw BIN track from [Blade Maker (Japan)](http://redump.org/discs/quicksearch/blade-maker/).
   Check the file against the values below before patching.
3. With xdelta3 on your path, run this in the folder containing the patch and the original BIN.

```sh
xdelta3 -d -B 108617712 -s "Blade Maker (Japan).bin" Blade_Maker_EN_v{VERSION}.xdelta blade_maker_en.bin
```

4. Save the following three lines as `blade_maker_en.cue` next to the new BIN.

```text
FILE "blade_maker_en.bin" BINARY
  TRACK 01 MODE2/2352
    INDEX 01 00:00:00
```

5. Cold boot the new CUE in your emulator. Loading a state from a different build can restore old
   text and code. Use an in-game memory card save to resume. Tested in PCSX-Redux QA fork qa-3.

| File | Size and checksums |
|---|---|
| Blade Maker (Japan).bin | {BASE} |
| Original MD5 | f32ed5a72718116d0a6d9aef149ead94 |
| blade_maker_en.bin | {PATCHED} |

## Translation status

| Part | Status |
|---|---|
| Story, tutorials, names, items and menus | English |
| Title, maps, shop graphics and cards | English |
| Opening movie and credits | Already in English. Audio unchanged. |
| Name entry | Characters have fixed names. |

**Known issue.** Reuter's final accounts can drop zeros in amounts over 9,999 G. This display
problem also occurs in the original game's number formatting code.

Original game © Shoeisha. This project is independent of Shoeisha. Translation and tools by
Minh-Nhat Ton-That's [localization project](https://github.com/mtlgames/blade-maker-en), with
AI assistance from Claude and OpenAI Codex. The location cards use MedievalSharp (SIL OFL 1.1).
[Report problems](https://github.com/mtlgames/blade-maker-en/issues) with a screenshot or a save if possible.
