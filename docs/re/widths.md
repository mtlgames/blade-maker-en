# English text limits

Run `python -X utf8 tools/marker_check.py` from the root. It builds a disposable marker disc at the usual
build path. Run `python -X utf8 tools/build.py` to restore the translation build. Keep `script/` free of markers.

## Reading the evidence

- `build/stage/markers.tsv` maps each bracketed base-36 ID to the original script ID and exact encoded bytes.
  The audit reads back all 19,730 records in instruction order or at fixed addresses, checks nine preload
  copies, then cold boots the disc. A marker identifies the source record. Some graphics show only slices
  of it, such as the STR/DEF/AGL labels and the right column of the equipment categories.
- `docs/boxes.tsv` gives safe English letters per line and one measured shot per group. For the actual
  title, script and overlay screens see `work/qa/shots/width/`. The regular tour is reused only for a
  matching disc and probe hash. The ASCII and choice fixture and the two substitution probes boot anew.
  All debug state changes live in Lua, outside the patch. Delete `work/qa/shots/width/tour.sha256` to force
  all routes again.
- `build/stage/widths.tsv` is the control-free export for the skill's boxes.py. It excludes the 27 EXE
  diagnostics sent to printf (0x80020644 passes the string to 0x8004CA84 with "%s" and a newline).
  Keep those ASCII within max bytes. They have markers for log identification. The combined speaker/body
  strings have an extra #2 line in the export. Control-only instructions stay unmodified.
- `tools/debug/type.lua` logs both rendering paths, arguments, entry reads, window sizes and assertions.
  The sale route stops at the results screen. Continuing past RET after a forced jump into a subroutine
  can trip the VM's return-depth assertion (80010040). Use the real caller for playthrough QA.

## Fitting rules for phase 6

Use `insert.english` with printable ASCII and brace-quoted controls, for example
`{!0}{P-}Alef{!2}{P2}{@}`. Plain punctuation is encoded as letters. Leave implicit ctx instructions
in the bytecode. Preserve the exact order of the existing controls. Use explicit {@} for added breaks
only in fields that accept them. Keep the pre-existing line count and breaks of indexed menu tables.
The dynamic script viewer accepts original IDs alongside `--disc build/blade_maker_en.cue --bm build/stage/tree/BM.BIN`.

- Each 95 is parsed independently. Group all contiguous 95s before 97 for context. The game can scroll
  through multiple rows even without stored breaks. Wrap English at words, at most 30 letters in the
  210 px paper window or 40 in the 280 px black narration strip (#30). The name takes row one.
  The ring holds 127 pending pairs safely. Count total encoded pairs including variable expansions and
  odd runs across a message before adding pages. The six-row fixture fills 90 pairs.
- Menu sprites advance 16 px per pair. Round each run between directives up to an even length.
  H and D numbers occupy whole tiles, I can occupy eight. The merchant stock row reserves 14 letters
  before the two-digit count, then four more letters. Preserve both selections in the 28-letter
  haggle row. Use 10 letters for a quantity fraction, 20 for a price total. The card prompt can resize
  per message. The three-line check prompt measured 240 px, the save rows 256 px.
- Tutorial windows are sized per entry. Use `build/stage/help-limits.tsv` in preference to group maxima.
  The calls to 0x80030E94 pass entry in a0 (low byte), position in a1/a2 and width in pairs in a3.
  Sales entries 10–22 in 11100 and 19000 use 8,14,14,8,8,8,8,16,15,14,11,7,12 pairs. Workshop
  entries 10–21 in 19010 use 9,12,11,10,13,9,13,9,9,12,10,13. See the full rows in the 2000_sale_menu
  and 9010 shots. The marker check also validates the original text against the per-entry limits.
- Item descriptions (19990) use automatic 26-letter rows. Insert ordinary spaces to align words to rows.
  The first entry exercises five full rows. Keep the whole file within 12,288 bytes including the entry table.
- The overlays copy literal byte counts to the stack and pass fixed end addresses. Fill to the original
  encoded length with space glyphs. Zero padding inside the string can cause an assertion. For 19995:800c4564
  the item selector is patched at byte 4. For 19998:800c4684 keep 8 letters on the left then 2,2,2,6,4
  on the right. For 19998:800c4448 preserve the four rows of 24 letters, including spaces between fields.
  The cost/price captions, upgrade/effect labels and days/count captions share that image. The inventory
  screen takes separate stat tiles from 19998:800c46c4. Check every crop after translation.
- All names in the EXE have a 16-byte limit before NUL. `tools/debug/fields.lua` exercises an enemy name
  in the stock column and a furnishing in the merchant list. These are forced displays. References to
  the monster records at 0x80028070 and 0x8002822C read battle statistics. No natural enemy-name window
  was identified. If one appears during the story tour, measure it before accepting longer names.

This phase checks insertion and representative windows. It does not prove every story branch, variable value,
sprite slice, image label or final English wrap. Graphics remain Japanese until the graphics pass.

## What phase 6 built on these limits

- A message is one unit (`tools/units.py`): the English of a whole message sits in `en` of its first string, and the
  build wraps it over the message's strings. A repeated message (same speaker, box and Japanese) is translated once.
  At most 118 pairs are queued per message; `insert.check_queue` fails the build above that.
- Choice windows grow to their longest English option, up to 24 letters (192 px): `insert.widen` edits the width in
  the choice instruction and in the ones that save and restore the background.
- The labels of the recipe and item screens are cut from strips of text. `tools/labels.py` moves the cuts so that HP
  Heal, Timed, Summon, Invincible, Bomb and Up fit in full, and gives the category list a longer string. Seen in game
  with `tools/debug/item.lua`, which shows any item in the stock screen (item ids: weapons and items from 0).
- The question on the way out of a room or shop (`leave` in `docs/boxes.tsv`) had a window of its own, 80 px wide, not
  the menu's 96: it cut "Back to Shop" to "Back to Sh". Found by walking out in phase 8; `tools/labels.py` (`EXIT`)
  makes it 96.
- An odd run before a colour change leaves half a blank cell; `insert.english` moves the neighbouring space or mark so
  that no gap shows.
- Music Player shows the description of Iron Ore, and Summoner says "Other": the original does both.
