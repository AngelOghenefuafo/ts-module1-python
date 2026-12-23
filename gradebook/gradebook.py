import csv
import os
import statistics
import sys


def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"


def validate_args(argv):
    if len(argv) < 2:
        sys.exit("Error: Missing CSV filename argument.")
    if len(argv) > 2:
        sys.exit("Error: Too many arguments. Please provide a single CSV file.")

    filepath = argv[1]
    if not filepath.lower().endswith(".csv"):
        sys.exit("Error: Input file must have a .csv extension.")
    if not os.path.isfile(filepath):
        sys.exit(f"Error: File '{filepath}' does not exist.")
    return filepath


def parse_students(filepath):
    students = []
    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = (row.get("name") or "").strip()
            course = (row.get("course") or "").strip()
            raw_score = (row.get("score") or "").strip()
            try:
                numeric_score = float(raw_score)
                if numeric_score.is_integer():
                    numeric_score = int(numeric_score)
            except ValueError:
                print(f'Skipping {name or "row"}: score "{raw_score}" is not a number')
                continue

            students.append({
                "name": name,
                "course": course,
                "score": numeric_score,
                "grade": letter(numeric_score),
            })
    return students


def save_report(students, output_path):
    ranked = sorted(students, key=lambda item: item["score"], reverse=True)
    with open(output_path, mode="w", newline="", encoding="utf-8") as file:
        for student in ranked:
            file.write(f"{student['name']},{student['score']},{student['grade']}\n")


def main():
    filepath = validate_args(sys.argv)
    students = parse_students(filepath)

    if not students:
        sys.exit("Error: No valid student records to process.")

    scores = [s["score"] for s in students]
    mean_val = statistics.mean(scores)
    median_val = statistics.median(scores)
    highest = max(students, key=lambda s: s["score"])
    lowest = min(students, key=lambda s: s["score"])

    report_path = os.path.join(os.path.dirname(os.path.abspath(filepath)), "report.txt")
    save_report(students, report_path)

    print(f"Students: {len(students)}")
    print(f"Mean: {mean_val}")
    print(f"Median: {median_val}")
    print(f"Highest: {highest['name']} ({highest['score']})")
    print(f"Lowest: {lowest['name']} ({lowest['score']})")
    print("Report saved to report.txt")


if __name__ == "__main__":
    main()