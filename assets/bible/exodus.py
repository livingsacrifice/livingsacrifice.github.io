import json
import re
import requests

BASE_URL = "https://sacred-texts.com/bib/cmt/gill/rev{:03d}.htm"

result = {
    "book": "Revelation",
    "chapters": {}
}

# Matches:
# <p align="center"><A HREF="...">Genesis 1:1</A></p>
VERSE_PATTERN = re.compile(
    r'<p\s+align="center">\s*<A[^>]*>\s*Revelation\s+(\d+):(\d+)\s*</A>\s*</p>',
    re.IGNORECASE,
)

MARGNOTE_PATTERN = re.compile(
    r'<p>\s*<span class="margnote">.*?</span>\s*</p>',
    re.IGNORECASE | re.DOTALL
)

for chapter in range(1, 23):
    url = BASE_URL.format(chapter)

    print(f"Downloading {url}")

    html = requests.get(url, timeout=30).text

    matches = list(VERSE_PATTERN.finditer(html))

    verses = {}

    for i, match in enumerate(matches):
        verse = match.group(2)

        start = match.start()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(html)

        verse_html = html[start:end]
        verse_html = MARGNOTE_PATTERN.sub("", verse_html, count=1)
        verse_html = verse_html.lstrip()

        verses[verse] = verse_html

    result["chapters"][str(chapter)] = verses

with open("gill_revelation.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2, ensure_ascii=False)

print("Done.")
