import csv
import os
import statistics
import sys


def load_scores(filepath):
    if not os.path.isfile(filepath):
        sys.exit(f"File not found: {filepath}")

    records = []
    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = (row.get("name") or "Unknown").strip()
            raw_score = (row.get("score") or "").strip()
            try:
                val = float(raw_score)
                if val.is_integer():
                    val = int(val)
                records.append((name, val))
            except ValueError:
                print(f'Skipping {name}: invalid score "{raw_score}"')
    return records


def main():
    default_csv = os.path.join(os.path.dirname(__file__), "scores.csv")
    filepath = sys.argv[1] if len(sys.argv) > 1 else default_csv
    records = load_scores(filepath)

    if not records:
        print("No valid scores found.")
        return

    scores = [s for _, s in records]
    print(f"Count: {len(scores)}")
    print(f"Average: {statistics.mean(scores):.2f}")
    print(f"Highest: {max(scores)}")
    print(f"Lowest: {min(scores)}")


if __name__ == "__main__":
    main()