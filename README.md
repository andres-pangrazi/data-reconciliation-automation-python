# Data Reconciliation Automation with Python

## Overview

This project automates a basic data reconciliation process between two datasets:

- an expected payments file;
- an actual payments file.

The script compares both files by employee and period, detects inconsistencies, and exports validation results into separate output files.

This type of validation is commonly used in reporting, data quality checks, payroll controls, operational audits, and data troubleshooting processes.

## Business Problem

In many reporting environments, analysts need to compare expected records against actual records to identify inconsistencies before reports are delivered or business decisions are made.

Manual validation can be slow and error-prone, especially when files contain missing records, duplicated IDs, extra records, or amount differences.

This project solves that problem by automating the reconciliation process with Python and Pandas.

## Project Structure

```text
data-reconciliation-automation-python/
│
├── input/
│   ├── expected_payments.csv
│   └── actual_payments.csv
│
├── output/
│   └── sample_outputs/
│
├── src/
│   └── reconciliation.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Input Files

### expected_payments.csv

Contains the expected payment records.

Main columns:

- employee_id
- employee_name
- period
- expected_amount

### actual_payments.csv

Contains the actual payment records.

Main columns:

- employee_id
- employee_name
- period
- actual_amount

## Validations Performed

The script performs the following checks:

1. Detects duplicated records in the actual dataset.
2. Identifies records that are expected but missing in the actual dataset.
3. Identifies extra records that exist in the actual dataset but not in the expected dataset.
4. Calculates amount differences between expected and actual values.
5. Compares total expected amount vs. total actual amount.
6. Compares totals grouped by period.
7. Generates a validation summary file.

## Outputs

The script generates CSV and TXT outputs in the `output/` folder.

Example output files:

```text
duplicated_actual_YYYYMMDD_HHMMSS.csv
missing_in_actual_YYYYMMDD_HHMMSS.csv
extra_in_actual_YYYYMMDD_HHMMSS.csv
amount_differences_YYYYMMDD_HHMMSS.csv
period_comparison_YYYYMMDD_HHMMSS.csv
validation_summary_YYYYMMDD_HHMMSS.txt
```

## Technologies Used

- Python
- Pandas
- Pathlib
- CSV files

## How to Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the script:

```bash
python src/reconciliation.py
```

## Example Summary

Example validation result:

```text
Process completed successfully.
Duplicated records in actual: 2
Missing records in actual: 2
Extra records in actual: 1
Amount differences: 3
Total difference: -15000
```

## Key Learnings

This project demonstrates how Python can be used to automate data validation and reconciliation tasks that are often performed manually in spreadsheets or SQL queries.

It applies concepts such as:

- reading input files;
- joining datasets;
- detecting duplicates;
- identifying missing and extra records;
- calculating differences;
- grouping and comparing totals;
- exporting validation results;
- generating execution summaries.

## Portfolio Description

Built a Python script to automate data reconciliation between two datasets, identifying missing records, duplicated IDs, extra records, amount differences and total mismatches, then exporting validation results into CSV and TXT files for review.

## Author

Andrés Pangrazi