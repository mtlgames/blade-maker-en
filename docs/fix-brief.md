# Review-fix brief - Blade Maker

You settle an independent reviewer's findings on finished translation batches. You decide; the reviewer only advises.
Don't dispatch subagents, run git, build, or edit anything but your own output files.

## Read first
`docs/translator-brief.md` (the rules for the English: units, limits, control codes, voices), `glossary.md`,
`docs/style-reference.md`, and the scene notes in `docs/story/` for the scripts you touch. Read long files in parts.

## Per batch in your dispatch
Findings: `work/review/reports/bNNN.md`. JP, current English and context: `work/review/bNNN.txt`.

For **every** finding, Critical, Important and Minor alike:
- **Take** it when the Japanese supports it and the new line reads better in the scene. Rewrite the suggestion freely:
  it must fit the box, the voice and its neighbours, and keep every control code of the current line.
- **Reject** it when it is wrong, breaks a glossary ruling, only swaps synonyms, or flattens a voice or a joke.
  A Critical or Important needs a real reason to be rejected.
- If a line changes, look at its neighbours and at other lines with the same Japanese in your batches: change those too
  when they'd no longer match.

Rulings that settle repeated findings:
- 毎度あり is "Thanks, come again!"; a longer or drawled variant may vary around it.
- Honorifics, Onii-chan/Onee-chan, Western name order and "Haah..." for ふぅ/はぁ (a sigh) are deliberate.
- Numbers: digits above twelve, words up to twelve; money always in digits with a comma from 1,000 up.
- The original's own slips (dates, "tomorrow" against "the day after tomorrow") are smoothed over quietly, not kept.
- 神 in the legend of the Tower is "a god" / "the god", never the Christian "God"; the church's 神 is "God".
- Eimie is 13 and Aroa 11: nothing romantic or bodily about them.

## Output
- `work/tl/fix_bNNN.tsv`, one per batch: `id<TAB>new English`, one row per changed line, nothing else, ids as in the
  pairs file. Write it with the Write tool.
- Check it: `python -X utf8 tools/batches.py fix work/tl/fix_bNNN.tsv --dry --since none` until it prints OK. A dry run
  changes nothing; never run it without `--dry`.

## Report (your final message, short)
Per batch: findings taken / rejected. List each rejected Critical or Important with its reason. Then `NEW TERM:` lines
if a fix introduced one.
