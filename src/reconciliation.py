import pandas as pd
from pathlib import Path
from datetime import datetime


def load_data(expected_path, actual_path):
    expected = pd.read_csv(expected_path)
    actual = pd.read_csv(actual_path)
    return expected, actual


def detect_duplicates(actual):
    duplicated_actual = actual[
        actual.duplicated(subset=["employee_id", "period"], keep=False)
    ]
    return duplicated_actual


def reconcile_data(expected, actual):
    reconciliation = expected.merge(
        actual,
        on=["employee_id", "period"],
        how="outer",
        suffixes=("_expected", "_actual"),
        indicator=True
    )

    reconciliation["amount_difference"] = (
        reconciliation["actual_amount"].fillna(0) -
        reconciliation["expected_amount"].fillna(0)
    )

    return reconciliation


def classify_results(reconciliation):
    missing_in_actual = reconciliation[reconciliation["_merge"] == "left_only"]
    extra_in_actual = reconciliation[reconciliation["_merge"] == "right_only"]

    amount_differences = reconciliation[
        (reconciliation["_merge"] == "both") &
        (reconciliation["amount_difference"] != 0)
    ]

    return missing_in_actual, extra_in_actual, amount_differences


def compare_totals(expected, actual):
    total_expected = expected["expected_amount"].sum()
    total_actual = actual["actual_amount"].sum()
    total_difference = total_actual - total_expected

    period_expected = expected.groupby("period")["expected_amount"].sum().reset_index()
    period_actual = actual.groupby("period")["actual_amount"].sum().reset_index()

    period_comparison = period_expected.merge(
        period_actual,
        on="period",
        how="outer"
    )

    period_comparison["period_difference"] = (
        period_comparison["actual_amount"].fillna(0) -
        period_comparison["expected_amount"].fillna(0)
    )

    return total_expected, total_actual, total_difference, period_comparison


def main():
    project_dir = Path(__file__).resolve().parent.parent

    input_dir = project_dir / "input"
    output_dir = project_dir / "output"
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    expected_path = input_dir / "expected_payments.csv"
    actual_path = input_dir / "actual_payments.csv"

    expected, actual = load_data(expected_path, actual_path)

    duplicated_actual = detect_duplicates(actual)
    reconciliation = reconcile_data(expected, actual)

    missing_in_actual, extra_in_actual, amount_differences = classify_results(reconciliation)

    total_expected, total_actual, total_difference, period_comparison = compare_totals(expected, actual)

    duplicated_actual.to_csv(output_dir / f"duplicated_actual_{timestamp}.csv", index=False)
    missing_in_actual.to_csv(output_dir / f"missing_in_actual_{timestamp}.csv", index=False)
    extra_in_actual.to_csv(output_dir / f"extra_in_actual_{timestamp}.csv", index=False)
    amount_differences.to_csv(output_dir / f"amount_differences_{timestamp}.csv", index=False)
    period_comparison.to_csv(output_dir / f"period_comparison_{timestamp}.csv", index=False)

    summary_path = output_dir / f"validation_summary_{timestamp}.txt"

    with open(summary_path, "w", encoding="utf-8") as summary:
        summary.write("Data Reconciliation Summary\n")
        summary.write("---------------------------\n")
        summary.write(f"Execution timestamp: {timestamp}\n")
        summary.write(f"Expected file: {expected_path.name}\n")
        summary.write(f"Actual file: {actual_path.name}\n\n")

        summary.write("Totals:\n")
        summary.write(f"Total expected: {total_expected}\n")
        summary.write(f"Total actual: {total_actual}\n")
        summary.write(f"Total difference: {total_difference}\n\n")

        summary.write("Validation results:\n")
        summary.write(f"Duplicated records in actual: {len(duplicated_actual)}\n")
        summary.write(f"Missing records in actual: {len(missing_in_actual)}\n")
        summary.write(f"Extra records in actual: {len(extra_in_actual)}\n")
        summary.write(f"Amount differences: {len(amount_differences)}\n")

    print("Process completed successfully.")
    print(f"Duplicated records in actual: {len(duplicated_actual)}")
    print(f"Missing records in actual: {len(missing_in_actual)}")
    print(f"Extra records in actual: {len(extra_in_actual)}")
    print(f"Amount differences: {len(amount_differences)}")
    print(f"Total difference: {total_difference}")
    print(f"Summary generated: {summary_path}")


if __name__ == "__main__":
    main()