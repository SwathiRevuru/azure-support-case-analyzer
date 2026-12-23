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


def print_report(cases):
    avg_hours, counts = average_by_category(cases, "hours")
    avg_scores, _ = average_by_category(cases, "score")
    worst = min(avg_scores, key=avg_scores.get)

    line = "=" * 52
    print(line)
    print("SUPPORT CASE ANALYSIS REPORT")
    print(line)
    print(f"Total cases analyzed: {len(cases)}\n")
    print(f"{'Category':<15}{'Cases':>6}{'Avg Hours':>12}{'Avg CSAT':>12}")
    print("-" * 45)
    for cat in sorted(avg_hours, key=avg_hours.get, reverse=True):
        print(f"{cat.title():<15}{counts[cat]:>6}{avg_hours[cat]:>12.2f}{avg_scores[cat]:>12.2f}")
    print("\n" + line)
    print(f"Lowest satisfaction: {worst.title()} (avg score {avg_scores[worst]:.2f} / 5)")
    print(line)


if __name__ == "__main__":
    print_report(load_cases("support-cases.csv"))
    for cat, avg in avg_hours.items():
        print(f"{cat}: {avg:.2f} hours")
