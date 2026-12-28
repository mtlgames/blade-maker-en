"""This game's text format for tools/batches.py: what an entry is, its limits and which codes must survive.

An entry is a whole message (tools/units.py), or one record for everything that isn't dialogue or narration.
"""
import csv
import fnmatch
import json
import re
from pathlib import Path

import extract
import insert
import marker_check
import units

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "script"
TOKEN = re.compile(r"\{[^}]*\}")  # control codes and placeholders; must survive translation
FREE = {"{@}"}  # layout codes the English may place freely
VARIABLE = r"\{[HID]\d+\}"  # a number or name the game draws: "1st" comes out as "1th"
AGREES = re.compile(  # a singular verb after an item name, or a singular article before it: "Gauntlets is", "a Gauntlets"
    r"\{I\d+\}\s+(?!as\b)[a-z]*s(?:n't)?\b|\b(?:an?|this|that|each|every|another|one)\s+\{I\d+\}", re.IGNORECASE)
PRINTF = re.compile(r"%[-+ 0#]*\d*(?:\.\d+)?[cdiouxXeEfgGs]")  # sprintf'd text: EN keeps JP's conversions in order
HONORIFICS = {"さん": "-san", "様": "-sama", "さま": "-sama", "くん": "-kun", "君": "-kun", "ちゃん": "-chan",
              "殿": "-dono"}  # only after a katakana name of the glossary
NEWLINE = "{@}"
PADS = set()
LISTS = {"map", "menu", "leave", "system", "roster", "card-slot", "options", "music", "card-heading", "haggle",
         "warning", "recipe", "categories", "attributes", "completed", "stats", "interest"}  # EN keeps JP's rows
DUPLICATE = 8  # a longer line said again by the same speaker is translated once; merge copies it
NAMES = ("item", "enemy", "material")


def docs():
    """[(path, records, entries)] per script file. entry: a unit plus max (letters per row), copies (repeats of it)
    and repeat (True on those)."""
    parsed = extract.scripts(extract.sources()[0])
    fields = insert.fields(parsed)
    helps = marker_check.help_limits(parsed)
    with open(ROOT / "docs/boxes.tsv", encoding="utf-8") as f:
        widest = {r[0]: r[2] for r in csv.reader(f, delimiter="\t") if r and not r[0].startswith("#")}
    first, loaded = {}, []
    for path in sorted(SCRIPT.glob("*.json")):
        records = json.loads(path.read_text(encoding="utf-8"))
        entries = units.units(records, lambda r: insert.group(r, *fields))
        for e in entries:
            box = e["box"]
            e["max"] = (units.CHOICE if box.startswith("choice") else units.DETAIL if box == "detail" else
                        helps.get(e["id"]) or int(widest.get(box) or 0))
            e["copies"] = []
            if "key" in e and len(e["jp"]) >= DUPLICATE:
                leader = first.setdefault((e["speaker"], box, e["jp"]), e)
                if leader is not e:
                    leader["copies"].append(e)
                    e["repeat"] = True
        loaded.append((path, records, entries))
    return loaded


def write_doc(path, doc):
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def untranslated(entry):
    return bool(units.WORDS.search(TOKEN.sub("", entry["jp"]))) and not entry["en"]


def needs_english(entry):
    """What split hands out: untranslated, and not the repeat of an earlier line."""
    return untranslated(entry) and not entry.get("repeat")


def group_of(entry):
    """Entries with the same value stay in one batch."""
    return entry["id"]


def entry_key(entry):
    return entry["id"]


def rows_allowed(entry):
    """Rows of dialogue: each one past the window is one more button press, so near the Japanese count."""
    jp_rows = entry["jp"].count(" / ") + 1
    return max(jp_rows + 1, -(-len(TOKEN.sub("", entry["jp"])) * 26 // (10 * entry["max"])))


def limit_label(entry):
    """Text: a target for the whole line in letters. Everything else: letters per row."""
    if "key" in entry:
        return str((entry["jp"].count(" / ") + 1) * entry["max"])
    return f"{entry['max']} per row" if entry["max"] else ""


def lines(en):
    """The English as the box shows it, one string per line."""
    return TOKEN.sub("", en.replace(NEWLINE, "\n")).split("\n")


def width(line, entry):
    return units.width(line)


def width_problems(entry, en):
    """Over the box's real limit, more rows than it shows, or more letters than the message queue holds."""
    if "box" not in entry:
        return []
    box, limit = entry["box"], entry["max"]
    record = entry["records"][0]
    if box in ("dialogue", "narration", "detail"):
        shown = units.wrap(en, limit)
        out = [f"a word wider than the {limit}-letter row" for r in shown if units.width(r) > limit]
        most = 5 if box == "detail" else rows_allowed(entry)
        if len(shown) > most:
            out.append(f"{len(shown)} rows of {limit} letters, at most {most}")
        if box != "detail" and sum(units.cells(r) for r in shown) > units.QUEUE:
            out.append(f"over the {2 * units.QUEUE}-letter message queue")
        return out
    if box in NAMES or box == "assert":
        return [f"over the {record['max']}-byte slot"] if len(en) > record["max"] else []
    if box == "categories":
        return [] if [len(r) for r in lines(en)] == [16] * 5 else ["want 5 rows of two 8-letter columns"]
    if "max" in record:  # the overlays copy an exact byte count; the build fills the end with spaces
        have, want = len(insert.english(en)), len(record["jp"].encode("cp932"))
        return [f"{have} bytes, the overlay copies {want}"] if have > want or (want - have) % 2 else []
    out, digits = [], ""  # a number format lasts past the end of its row
    for row in en.split(NEWLINE):
        if limit and units.width(digits + row) > limit:
            out.append(f"over the {limit} limit: {row!r}")
        digits = "".join(re.findall(r"\{%..\}", row)[-1:]) or digits
    if len(lines(en)) > len(lines(entry["jp"])) and box != "sales-help":
        out.append(f"{len(lines(en))} rows, JP {len(lines(entry['jp']))}")
    return out


def story(synopsis):
    """[(chapter, [entries in story order])]: each `## heading` of the synopsis with a `scripts: GLOB ..` line (globs
    under script/, in story order)."""
    loaded = {path.stem: entries for path, _, entries in docs()}
    out, heading = [], None
    for line in synopsis.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()  # "Who is who" has no scripts line: no empty chapter to review
        elif heading and line.lower().startswith("scripts:"):
            out.append((heading, []))
            for g in line.split(":", 1)[1].split():
                for stem in sorted(s for s in loaded if fnmatch.fnmatch(s, g)):
                    out[-1][1].extend(loaded[stem])
    return out


def encodable(char):
    """The font has printable ASCII."""
    return " " <= char <= "~"
