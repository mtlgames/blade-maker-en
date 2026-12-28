# Visual-QA reviewer brief - Blade Maker (PlayStation, 1998)

You review contact sheets from the English build's QA tour and give each one a verdict. Read-only on everything except
your one verdict file: no edits to the repo, no git, no subagents.

## The sheets
Yellow labels and dark purple margins belong to the sheet, not to the game. The number after `f` is a frame number, a
label like `12000:01a4` is the id of the text, `2/3` the page of a message.
- `text/`: the message windows of the story at 2x, one tile per page: `paper` (parchment, 3 rows) and `strip`
  (narration, 4 rows). Every row of them was already compared with the script letter by letter, so spelling is safe:
  look at how it sits in the window, and at what the words say.
- `frames/`: whole screens of a scene, for the picture around the text. A label starting with `w` is a card or a title
  that waits for the button, `c` a choice.
- `choices/`: every choice window.
- `menus/`: menus, maps, item pages, item cards, battles, lessons.

A sheet may come with the original Japanese game's sheet beside it (left English, right Japanese). Its frames were taken
at the same moment, so dialogue there can be a page ahead or behind, and a message window can be empty between two
messages while the other half shows one (each message was checked in its own run); a tile marked `(no twin)` is black.
None of this is an issue. An empty menu, label or plate still is.

## Judge
An `issue` is any of:
- Japanese still visible in the English half;
- text overflowing a box, clipped by a frame, cut at the end (`Main S` for Main Street), or running off screen;
- text off-centre where the original centres it: a map's name plate, a heading;
- garbage tiles, wrong or missing glyphs, a strike or stray pixels across letters;
- a word split at the end of a row;
- an empty box or label where the original has text;
- a cursor or icon covering a letter; two choices joined on one line; text left over from the previous screen;
- numbers that touch or cover a word;
- a name that differs from the glossary;
- English that is plainly wrong or makes no sense where it stands.

A defect that repeats across tiles or sheets is an `issue` on every sheet it shows on. "Looks systematic", "minor" or
"nit" is never a reason for `ok`. Name the tile and the exact words, so it can be found again.

Standing non-bugs, `ok`:
- anything that is the same in the original's half;
- a black tile labelled `(no twin)` in the original's half: no shot of that moment exists, judge the English alone;
- text still typing out, a window opening, a fade, a cursor mid-blink, a scene still loading;
- the window scrolls one row at each press: the first row or two of a page repeat the last page's, a page can start in
  the middle of a sentence, and a page can end in the middle of one;
- the letters stand 8 pixels apart, all the same width;
- a short last row, and one-word rows, in story windows;
- `......`, `...!` and the like as a whole line, also as the last row under a sentence that ends in a full stop;
- `container` in scene 14530: the Japanese is 入れ物 there, not the 器 that the glossary calls `vessel`;
- a name plate on the maps up to half a letter left or right of the middle; an empty plate on the world map (the
  character is nowhere);
- the art's own English lettering, and its old spelling: `A balance sheet of this day`, `Equipment Possible Character`,
  `Expendable`, `World map`, the blackletter headings with a large last letter, the cards' `Item`;
- an item page that shows the katana picture with another item's name and text (the tour forces the item), and stock
  numbers all 99, 01 or 00;
- the full-width figures of the party page;
- each checked beside the original, which shows the same: a warning's dark band lets the page under it show through
  (`Production takes too long`, `Not enough materials`, `No more room in storage`); a list cuts its first and last row
  in half while it scrolls; the lessons' pointer line crosses the word it points at, and the up arrow covers the middle
  of the `Trade` heading; in `card_message` tiles the cursor stands under the last row (the tour forces the message);
- `item69`, Music Player, with the text of an ore (`A mineral found in any mine`): furnishings have no text of their own,
  the original shows the ore's text there too;
- materials whose whole description is `?` (Adamant, White Plum, the `... Matter` ones, those without a picture too);
- `sorcerer` for 魔術師 in the text of Divine Water (`mage` is another word, 魔導師), and `plant` for Dark Blood: the
  original says 植物;
- figures the game draws from a number, without a separator: `5000 G`, `0 G`, `00 G`;
- a brown brick square over the shop, or a room without its people, in scenes the tour enters straight (the original
  shows the same);
- a sheet named `pieces` or a dialogue crop with an odd speaker over the wrong room: the string viewer shows messages
  the story branches to in one fixed room, with made-up orders (`Bastard Sword`, 99).

## Verdicts
One line per id in the chunk: `id<TAB>ok|issue<TAB>what and where`.
