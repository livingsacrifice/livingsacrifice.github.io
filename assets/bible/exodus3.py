import json
import re
from pathlib import Path

TRUNCATE_PATTERN = re.compile(
    r'<p><div class="filenav">.*',
    re.DOTALL,
)


def clean_html(text: str) -> str:
    return TRUNCATE_PATTERN.sub("", text)

def recurse(obj):
    if isinstance(obj, dict):
        return {k: recurse(v) for k, v in obj.items()}

    if isinstance(obj, list):
        return [recurse(v) for v in obj]

    if isinstance(obj, str):
        return clean_html(obj)

    return obj

for path in Path(".").glob("gill_*.json"):
    print(f"Processing {path.name}")

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    data = recurse(data)

    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print("Done.")
