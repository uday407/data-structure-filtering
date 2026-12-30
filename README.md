# Data Structure Filtering (Day 1 - Task 2)

A simple Python script that reads CSV and nested JSON files, filters and transforms the records, and writes summary audit files to disk.

## Files

```text
task-02-data-structure-filtering/
├── .gitignore
├── filter_data.py
├── README.md
├── data/
│   ├── employees.csv
│   └── projects.json
└── output/
    ├── active_employees_audit.csv
    └── summary_audit.json
```

## What It Does

1. Reads `data/employees.csv` and filters employees where `status == "Active"` and `salary >= 40000`.
2. Transforms each record (uppercase `name` and calculates `annual_salary`).
3. Reads nested `data/projects.json` and filters projects where `status == "active"`, pulling out nested `lead.name` and tag count.
4. Writes two audit files inside `output/`:
   - `output/active_employees_audit.csv`
   - `output/summary_audit.json`

## How to Run

1. Open CMD inside this folder:
```cmd
cd /d E:\uday\ten-python-internship\day-01\task-02-data-structure-filtering
```

2. Run the script (uses only Python standard library modules `csv`, `json`, `os`):
```cmd
python filter_data.py
```

## GitHub Push Steps

```cmd
git remote add origin https://github.com/uday407/data-structure-filtering.git
git push -u origin main
```
