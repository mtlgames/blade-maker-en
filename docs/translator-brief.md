# Translator brief - Blade Maker (PlayStation, 1999)

You translate part of the Japanese script of Blade Maker into English for a fan patch. A light, talky comedy about
Alef, who inherits a weapon shop and its debt, with six adventurers whose own stories get serious.
Work only on the batches named in your dispatch, one at a time in the order given, each to a passing check before the next. Do all translation yourself; do not dispatch subagents.
Read files over ~4 KB in parts (Read with offset/limit); a whole read of a big file may come back cut.

## Read first
1. `docs/style-reference.md` - character voices and example lines. Match this voice.
2. `build/terms_<batch>.txt` - binding glossary rows for this batch (full table and rulings in `glossary.md`).
3. `docs/synopsis.md` - plot, routes, who is who and the late reveals. Don't give a reveal away early.
4. In `docs/story/<part>.md` only the sections for the script files in your batch (the id's first five digits; the
   synopsis says which part holds which files), plus its "Late reveals". They say who speaks in unlabeled lines, what
   each choice branch answers, which lines are alternatives and which must match elsewhere. Glossary names win over theirs.

## Input: `work/tl/<batch>.tsv`
`id<TAB>speaker<TAB>form<TAB>limit<TAB>Japanese`. One line is one whole message; ` / ` marks where the Japanese broke
its rows: translate the message as one utterance and don't write ` / `. Lines are in script order.
- form: dialogue | narration | choiceNN (an option the player picks) | detail (item description) | menu kinds.
- limit: for text, the letters that fill as many rows as the Japanese has: aim at or under it. The tool wraps at 30
  letters a row for dialogue, 40 for narration; one row more than the Japanese passes, much more does not.
- choice: 24 letters at most. detail: 5 rows of 26 letters, wrapped by the tool.
- Speaker column empty: the last speaker goes on, or Alef narrates, or an unlabeled passer-by speaks. The label on
  screen comes from elsewhere: never write the speaker's name into the line.
- A line you have translated in the same words (shop greetings, reactions to a price) gets the same English again.

## Output: `work/tl/<batch>.out.tsv`, written with your file-write tool (not a shell heredoc)
`id<TAB>English`, every input id once, same order. Plain printable ASCII: straight quotes, `...`, `--`. No quotation
marks around spoken lines: the box shows who speaks. Quotes only for quoted words. Thoughts the Japanese puts in （ ）
keep plain parentheses.
Write `{@}` only where a row must break (rare: a list, a joke's pause).

## Codes
`{#70}`, `{#10}` (colour on, off), `{!6}`, `{H1801}` (a number), `{I0}` (an item name), `{D0}` (a number of days):
copy each one, placed where the English needs it but in the order of the Japanese. A colour pair wraps the matching
words. No a/an before {I0} and no singular verb after it (it can be "Gauntlets": "I haven't finished {I0} yet", not
"{I0} isn't done yet"), no suffix after a number, and phrase around singular/plural: "another {D0}-day wait" beats
"{D0} days" and doesn't read like a menu.

## Validate
Run `python -X utf8 tools/batches.py check <batch>` from the repo root and fix every reported id until it prints OK.
Dry-run one line with `python -X utf8 tools/batches.py fit "text" --id <id>`. When the check asks for a glossary name
where natural English would use "he" or "you", rework the sentence so the name fits. If the rule is plainly wrong for a
line (the word means something else there), report `CHECK: id - why` and leave that one failing.

## Style
- Faithful: keep the information and order of ideas; adapt idiom, not meaning; add nothing, skip nothing. Adapt
  wordplay so the joke still lands (no translator notes).
- Keep the speaker audible. Register markers must turn into English devices, not vanish: old men's じゃ/のう/わし, rough
  men's ぜ/ねぇ/やがる ("ain't", "ya", "damn"), feminine かしら/わよ/のね, polite です/ます/ございます, whines and drawls
  (stretched words). A line any speaker could have said is a mistake.
- Use names and terms exactly as in the glossary. Never abbreviate to fit. If a line can't fit without losing meaning,
  keep the meaning, cut padding, and report it as `LONG: id`.
- Honorifics stay, hyphenated, exactly where the Japanese has them (Ylis-san, Alef-sama, Ford-kun, Onii-chan). None in
  the Japanese, none in the English. お客様 is "sir", "ma'am" or "customer".
- Punctuation: … runs -> `...`; ！？ -> `!?`; ！！ -> `!!`; ～ -> stretched letters ("Heyyy") or nothing. American spelling.
- Natural spoken English with contractions, unless the style row says few. No calques: しかたない is not always "it can't be helped",
  まったく is not "really now", お疲れさま is not "you must be tired", よろしく is whatever fits the moment.
- Interrupted or trailing speech stays so. Lines that are one sentence cut over several messages must read in sequence.
- Money "300,000 G"; ages, dates and amounts exact.

## Consistency
Never edit `glossary.md` or any tool. For a recurring name or term not in it, pick a form, use it consistently, and report it.

## Report (reply with only this)
Files written and entry count; then any lines: `NEW TERM: jp -> en`, `UNSURE: id - note`, `LONG: id - note`, `CHECK: id - why`.
