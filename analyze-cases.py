#!/usr/bin/env python3
"""Analyze support case data from a CSV file.

Reads support cases, then reports:
  - average resolution time per category
  - the category with the lowest average satisfaction score
"""

import csv
import sys
from collections import defaultdict

DEFAULT_FILE = "support-cases.csv"


def load_cases(path):
    """Read the CSV and return a list of cleaned case dictionaries.

    Rows with missing or non-numeric values are skipped with a warning.
    """
    cases = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2):  # line 1 is the header
            try:
                if not row["case-id"].strip():
                    raise ValueError("missing case-id")
                cases.append({
                    "case_id": row["case-id"].strip(),
                    "category": row["category"].strip().lower(),
                    "hours": float(row["resolution-hours"]),
                    "score": float(row["satisfaction-score"]),
                })
            except (KeyError, ValueError, AttributeError):
                print(f"Warning: skipping bad row on line {line_num}: {row}")
    return cases


def average_by_category(cases, field):
    """Return {category: average of `field`} and {category: case count}."""
    totals = defaultdict(float)
    counts = defaultdict(int)
    for case in cases:
        totals[case["category"]] += case[field]
        counts[case["category"]] += 1
    return {cat: totals[cat] / counts[cat] for cat in totals}, dict(counts)


def print_report(cases):
    avg_hours, counts = average_by_category(cases, "hours")
    avg_scores, _ = average_by_category(cases, "score")
    worst_category = min(avg_scores, key=avg_scores.get)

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
    print(f"Lowest satisfaction: {worst_category.title()} "
          f"(avg score {avg_scores[worst_category]:.2f} / 5)")
    print(line)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE
    try:
        cases = load_cases(path)
    except FileNotFoundError:
        print(f"Error: could not find '{path}'. Run this from the folder containing the CSV.")
        sys.exit(1)

    if not cases:
        print("Error: no valid cases found in the file.")
        sys.exit(1)

    print_report(cases)


if __name__ == "__main__":
    main()
