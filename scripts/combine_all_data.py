
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "csv"
OUTPUT = ROOT / "combined"

OUTPUT.mkdir(exist_ok=True)

LEVELS = ["n5", "n4", "n3", "n2"]
DATASETS = ["vocab", "kanji", "grammar"]

def combine_dataset(dataset):
    all_rows = []

    for level in LEVELS:
        file = SOURCE / f"{dataset}-{level}.csv"

        if not file.exists():
            print(f"Missing: {file.name}")
            continue

        print(f"Reading: {file.name}")

        with file.open(
            "r", encoding="utf-8-sig", newline=""
        ) as f:
            reader = csv.DictReader(f)

            for row in reader:
                row["JLPT_Level"] = level.upper()
                all_rows.append(row)

    if not all_rows:
        print(f"No data found for {dataset}")
        return

    headers = list(dict.fromkeys(
        key for row in all_rows for key in row
    ))

    output_file = OUTPUT / f"{dataset}-all.csv"

    with output_file.open(
        "w", encoding="utf-8-sig", newline=""
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=headers, extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"SUCCESS: {output_file.name}")
    print(f"Entries: {len(all_rows)}\n")


for dataset in DATASETS:
    combine_dataset(dataset)

print("All JLPT datasets processed!")
