# Graphics text survey

Method: every TIM in every archive file rendered to sheets (`python -X utf8 tools/tim.py sheets work/sweep`), plus the
packed TIMs inside the 60000s bundles and the movie frames. All sheets were looked at. Phase 8 adds anything the sweep
missed.

All rows are redrawn by `tools/gfx.py`, which the build runs: it edits palette indices of the original image, so each
palette keeps working. `python -X utf8 tools/gfx.py` writes the results to `work/gfx/en/` for a look;
`tools/translate_check.py` fails when a row below has no redraw or the build still holds a Japanese copy.

## To redraw
Seen in game: a scene of `tools/debug/scenes.tsv`, or a job of `tools/menu_tour.py` (shots in `work/qa/menus/en/`).

| Id | What | Japanese (or misspelt English) | Seen in game |
|---|---|---|---|
| 9994, 9995 | title logo | small ブレードメーカー under the English logo: removed | scene `title` |
| 9850 | daily balance sheet | 本日の売り上げ, 本日の来客数, 現在の資金, 現在の財産, 現在の借金, 人 | `800` |
| 9851 | weekly balance sheet | 今週の売り上げBEST・3, 今週の総来客数, 人 | `1310_week` |
| 9999 | shop UI atlas | 売値, 利益, 原価 | `9000_via2090` |
| 9110 | world-map UI | six names in katakana (アニタ, イリス, エイミー, クレイブ, ラスティン, フォード) | job `send` |
| 9801 | menu atlas | (1ヶ) beside the prices of a recipe; list title Halbert | `1330_forge_detail_via2090` |
| 6000 | full-screen card | 今回はとりあえずここまでです... (a leftover development card) | no script loads it |
| 6800, 6801 | location card, left and right part | 施術都市 アーカムの一角 | `2000` |
| 6810, 6811 | location card | ダーラントへの街道 | `2000`, about 40 presses in |
| 6820, 6821 | location card | 王都ダーラント | `2000`, about 75 presses in |
| 510 | item cards | Siranui, Ryuzetu | jobs `card0_00`-`card0_11` |
| 511 | item cards | Bore Tail, Rapter Edge, Red Spinnel, Halbert | jobs `card0_12`-`card0_23` |
| 512 | item cards | Sentorn | jobs `card0_24`-`card0_32` |
| 530 | item cards | Powerd, Bluster | jobs `card2_00`-`card2_11` |
| 531 | item cards | Sestece | jobs `card2_12`-`card2_18` |
| 540 | item cards | Rey Stone, Lustnum | jobs `card3_00`-`card3_11` |
| 541 | item cards | White Pulm, Zebure Horn | jobs `card3_12`-`card3_23` |
| 542 | item cards | Consecrated Water, Spinnel Oil, Misril, Meteor Robe | jobs `card3_24`-`card3_33` |

The corrected spellings follow D9 and the item tables of `glossary.md`. 520 and 521 (armour) have no mistakes.

## Already English (leave)
The other item cards (520, 521, 543), skill names (10), battle and menu labels (9801, 9998), PUSH START BUTTON and
title menu (9992), balance sheet headings, credits (9500-9510), Bad End card (6700), numbered cards (532, 550-554),
movie text.

## Copies
The 60000-62999 bundles hold packed copies of many images; `bmarc.bundles` replaces each copy of a redrawn one.

## Blank
9600-9614 (all pixels index 0) and 9996 render empty.
