import csv
from collections import defaultdict


def load_cases(path):
    cases = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cases.append({
                "case_id": row["case-id"].strip(),
                "category": row["category"].strip().lower(),
                "hours": float(row["resolution-hours"]),
                "score": float(row["satisfaction-score"]),
            })
    return cases


def average_by_category(cases, field):
    totals = defaultdict(float)
    counts = defaultdict(int)
    for case in cases:
        totals[case["category"]] += case[field]
        counts[case["category"]] += 1
    return {cat: totals[cat] / counts[cat] for cat in totals}, dict(counts)


if __name__ == "__main__":
    cases = load_cases("support-cases.csv")
    avg_hours, counts = average_by_category(cases, "hours")
    for cat, avg in avg_hours.items():
        print(f"{cat}: {avg:.2f} hours")
