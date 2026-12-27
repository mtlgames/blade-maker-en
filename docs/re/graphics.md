# Graphics text survey

Method: every TIM in every archive file rendered to sheets (`python -X utf8 tools/tim.py sheets work/sweep`), plus the
packed TIMs inside the 60000s bundles and the movie frames. All sheets were looked at. Not yet seen in the running
game, so phase 8 adds anything the sweep missed (names of screens below are from the art).

## To redraw
| Id | What | Japanese |
|---|---|---|
| 9994/9995 | title logo | small ブレードメーカー under the English logo (D5: the logo has an official English name, so remove or replace the small kana) |
| 9850 | daily balance sheet | 本日の売り上げ, 本日の来客数, 現在の資金, 現在の財産, 現在の借金, 人 |
| 9851 | weekly balance sheet | 今週の売り上げBEST・3, 今週の総来客数, 人 |
| 9999 | shop UI atlas | 売値, 利益, 原価 |
| 9110 | world-map UI | character name list in katakana (アニタ, イリス, エイミー, クレイブ, ラスティン, フォード) |
| 6000 | full-screen card | 今回はともあれここまでです... (a development placeholder; zoom and translate) |
| 6800+6801, 6810+6811, 6820+6821 | location title cards (256 px left part + 64 px right part) | 施術都市 アーカムの一角, ダーラントへの街道, 王都ダーラント |

The atlases 9801, 9998, 9999 and 9110 were zoomed: apart from the rows above their lettering is English.

## Already English (leave)
Item, weapon, armour and material name art (510-543), skill names (10), battle and menu labels (9801, 9998), PUSH START
BUTTON and title menu (9992), balance sheet headings, credits (9500-9510), Bad End card (6700), numbered cards
(532, 550-554), movie text.

## Copies
The 60000-62999 bundles hold packed copies of many images; replace every copy of a redrawn one.

## Blank
9600-9614 (all pixels index 0) and 9996 render empty.
