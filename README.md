# Azure Support Case Analyzer

**Status:** Complete
**Start Date:** Dec 18, 2026

## Purpose

A Python data processing script that reads support case data from a CSV file, calculates resolution time averages by category, and identifies patterns. It demonstrates Python fundamentals applied to real cloud support work experience.

## Connection to Cloud Engineering

This project bridges my Azure support background with the Python skills needed for data modernization work on Google Cloud Platform.

## Skills This Project Builds

- Reading and writing CSV files in Python
- Using loops and dictionaries to process data
- Calculating averages and finding patterns
- Formatting readable output reports

## Problem Statement

Support teams collect a lot of case data but often lack a quick way to see which categories take longest to resolve and which leave customers unhappy. This project turns a raw CSV export of support cases into a readable summary, so a support engineer or manager can spot problem areas in seconds.

## What It Does

- Reads support case data from a CSV file
- Calculates the **average resolution time per category**
- Identifies the **category with the lowest average satisfaction score**
- Prints a formatted summary report
- Skips malformed rows with a warning and fails gracefully if the file is missing

## Project Structure

```
azure-support-case-analyzer/
├── analyze-cases.py    # Analysis script
├── support-cases.csv   # Sample data (18 made-up cases)
└── README.md
```

## Data Format

| Column | Description |
|---|---|
| `case-id` | Unique case identifier (e.g. CS-482917) |
| `category` | billing, access, subscription, or technical |
| `resolution-hours` | Hours taken to resolve the case |
| `satisfaction-score` | Customer rating from 1 (worst) to 5 (best) |

All data is fictional and created for learning purposes.

## How to Run

Requires Python 3.8+ and no external libraries.

```bash
git clone https://github.com/YOUR-USERNAME/azure-support-case-analyzer.git
cd azure-support-case-analyzer
python3 analyze-cases.py
```

To analyze a different file:

```bash
python3 analyze-cases.py path/to/other-file.csv
```

## Sample Output

```
====================================================
SUPPORT CASE ANALYSIS REPORT
====================================================
Total cases analyzed: 18

Category        Cases   Avg Hours    Avg CSAT
---------------------------------------------
Technical           5       11.80        2.20
Billing             5        6.20        2.80
Subscription        4        4.62        3.50
Access              4        1.25        4.75

====================================================
Lowest satisfaction: Technical (avg score 2.20 / 5)
====================================================
```

## Key Insight From the Sample Data

Technical cases take the longest to resolve (about 11.8 hours on average) and also earn the lowest satisfaction. Access issues are resolved fastest and score highest, which suggests resolution speed and satisfaction are closely linked.

## What I Learned

- Reading and parsing CSV files with Python's built-in `csv` module
- Grouping and aggregating data with dictionaries
- Handling bad input and missing files without crashing
- Writing clear commit messages and documenting a project

## Future Improvements

- Export the report to a file
- Add charts with matplotlib
- Load data from Azure Blob Storage or Google Cloud Storage
- Add unit tests

## License

MIT
