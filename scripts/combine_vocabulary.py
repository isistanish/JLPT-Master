
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "combined"
OUTPUT.mkdir(exist_ok=True)

all_words = []

for level in ["n5", "n4", "n3", "n2"]:
    matches = list(ROOT.rglob(f"vocab-{level}.csv"))

    if not matches:
        print(f"Could not find N{level[1:]} vocabulary file")
        continue

    file = matches[0]
    print(f"Reading: {file}")

    with file.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            row["JLPT_Level"] = level.upper()
            all_words.append(row)

if all_words:
    headers = list(dict.fromkeys(
        key for row in all_words for key in row
    ))

    output = OUTPUT / "vocabulary-all.csv"

    with output.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(all_words)

    print("\nSUCCESS!")
    print(f"Total entries: {len(all_words)}")
    print(f"Saved to: {output}")
else:
    print("No vocabulary was imported.")
