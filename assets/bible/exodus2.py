import json
import re
from pathlib import Path

INPUT_FILE = "gill_1_kings.json"
OUTPUT_FILE = "gill_1_kings.json"

BOOK_MAP = {
    "gen": "Genesis",
    "exo": "Exodus",
    "lev": "Leviticus",
    "num": "Numbers",
    "deu": "Deuteronomy",
    "jos": "Joshua",
    "jdg": "Judges",
    "rut": "Ruth",
    "sa1": "1 Samuel",
    "sa2": "2 Samuel",
    "kg1": "1 Kings",
    "kg2": "2 Kings",
    "ch1": "1 Chronicles",
    "ch2": "2 Chronicles",
    "ezr": "Ezra",
    "neh": "Nehemiah",
    "est": "Esther",
    "job": "Job",
    "psa": "Psalm",
    "pro": "Proverbs",
    "ecc": "Ecclesiastes",
    "sol": "Song of Solomon",
    "isa": "Isaiah",
    "jer": "Jeremiah",
    "lam": "Lamentations",
    "eze": "Ezekiel",
    "dan": "Daniel",
    "hos": "Hosea",
    "joe": "Joel",
    "amo": "Amos",
    "oba": "Obadiah",
    "jon": "Jonah",
    "mic": "Micah",
    "nah": "Nahum",
    "hab": "Habakkuk",
    "zep": "Zephaniah",
    "hag": "Haggai",
    "zac": "Zechariah",
    "mal": "Malachi",

    "mat": "Matthew",
    "mar": "Mark",
    "luk": "Luke",
    "joh": "John",
    "act": "Acts",
    "rom": "Romans",
    "co1": "1 Corinthians",
    "co2": "2 Corinthians",
    "gal": "Galatians",
    "eph": "Ephesians",
    "phi": "Philippians",
    "col": "Colossians",
    "th1": "1 Thessalonians",
    "th2": "2 Thessalonians",
    "ti1": "1 Timothy",
    "ti2": "2 Timothy",
    "tit": "Titus",
    "plm": "Philemon",
    "heb": "Hebrews",
    "jam": "James",
    "pe1": "1 Peter",
    "pe2": "2 Peter",
    "jo1": "1 John",
    "jo2": "2 John",
    "jo3": "3 John",
    "jde": "Jude",
    "rev": "Revelation",
}

LINK_PATTERN = re.compile(
    r'<A\s+HREF="[^"]*/bib/kjv/([a-z0-9]+)(\d{3})\.htm#(\d{3})">([^<]+)</A>',
    re.IGNORECASE,
)


def replace_links(html: str) -> str:
    def repl(match):
        book_code = match.group(1).lower()
        chapter = int(match.group(2))
        verse = int(match.group(3))

        book = BOOK_MAP.get(book_code)

        if not book:
            # Leave unchanged if unknown
            return match.group(0)

        ref = f"{book} {chapter}:{verse}"

        return (
            f'<span class="verse-ref" '
            f'title="{ref}">{ref}</span>'
        )

    return LINK_PATTERN.sub(repl, html)


def recurse(obj):
    if isinstance(obj, dict):
        return {k: recurse(v) for k, v in obj.items()}

    if isinstance(obj, list):
        return [recurse(v) for v in obj]

    if isinstance(obj, str):
        return replace_links(obj)

    return obj


# Process every gill_*.json file in the current directory
for path in Path(".").glob("gill_*.json"):
    print(f"Processing {path.name}...")

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    data = recurse(data)

    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print("Done.")
