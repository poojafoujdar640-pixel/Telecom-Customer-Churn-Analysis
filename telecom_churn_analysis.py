"""
Telecom Customer Churn Analysis
================================
Exploratory data analysis of the IBM Telco Customer Churn dataset.

Run:
    pip install -r requirements.txt
    python telecom_churn_analysis.py

Optional:
    python telecom_churn_analysis.py --data "data/telco_customer_churn.xlsx"
    python telecom_churn_analysis.py --output "outputs"
"""

from pathlib import Path
import argparse

import pandas as pd
import matplotlib

# Use a non-interactive backend so charts can be generated on any machine.
matplotlib.use("Agg")
import matplotlib.pyplot as plt


CATEGORICAL_COLUMNS = [
    "gender", "SeniorCitizen", "Partner", "Dependents", "PhoneService",
    "MultipleLines", "InternetService", "OnlineSecurity", "OnlineBackup",
    "DeviceProtection", "TechSupport", "StreamingTV", "StreamingMovies",
    "Contract", "PaperlessBilling", "PaymentMethod",
]

CHART_COLUMNS = [
    "SeniorCitizen", "InternetService", "TechSupport", "Contract",
    "PaymentMethod",
]


def load_data(file_path: Path) -> pd.DataFrame:
    """Load Excel or CSV data and perform basic cleaning."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\n"
            "Make sure the dataset is in the data folder or pass --data."
        )

    suffix = file_path.suffix.lower()
    if suffix in {".xlsx", ".xls"}:
        data = pd.read_excel(file_path)
    elif suffix == ".csv":
        data = pd.read_csv(file_path)
    else:
        raise ValueError("Unsupported file format. Use .xlsx, .xls, or .csv.")

    data.columns = data.columns.astype(str).str.strip()

    for column in data.select_dtypes(include="object").columns:
        data[column] = data[column].str.strip()

    required_columns = {"Churn", "tenure", "MonthlyCharges", "TotalCharges"}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    data["TotalCharges"] = pd.to_numeric(data["TotalCharges"], errors="coerce")
    data["MonthlyCharges"] = pd.to_numeric(data["MonthlyCharges"], errors="coerce")
    data["tenure"] = pd.to_numeric(data["tenure"], errors="coerce")

    return data


def print_data_overview(data: pd.DataFrame) -> None:
    """Print dataset structure and data-quality checks."""
    print("\n" + "=" * 58)
    print("DATASET OVERVIEW")
    print("=" * 58)
    print(f"Rows: {data.shape[0]:,}")
    print(f"Columns: {data.shape[1]:,}")

    print("\nFirst five records:")
    print(data.head().to_string(index=False))

    print("\nDescriptive statistics:")
    print(data.describe(include="all").T)

    print("\nData types and non-null counts:")
    data.info()

    print("\nMissing values by column:")
    print(data.isna().sum())

    print(f"\nDuplicate rows: {data.duplicated().sum():,}")
    if "customerID" in data.columns:
        print(f"Duplicate customer IDs: {data['customerID'].duplicated().sum():,}")


def churn_summary(data: pd.DataFrame, column: str) -> pd.DataFrame:
    """Calculate customer counts and churn rate for each segment."""
    summary = (
        data.groupby(column, dropna=False)
        .agg(
            total_customers=("Churn", "size"),
            churned_customers=("Churn", lambda values: values.eq("Yes").sum()),
        )
    )
    summary["churn_rate_pct"] = (
        summary["churned_customers"] / summary["total_customers"] * 100
    )
    return summary.sort_values("churn_rate_pct", ascending=False).round(2)


def run_segment_analysis(data: pd.DataFrame) -> None:
    """Display overall churn and churn rates across customer segments."""
    print("\n" + "=" * 58)
    print("OVERALL CHURN")
    print("=" * 58)

    churn_counts = data["Churn"].value_counts(dropna=False)
    total_customers = len(data)
    churned_customers = int(data["Churn"].eq("Yes").sum())
    churn_rate = (
        churned_customers / total_customers * 100 if total_customers else 0
    )

    print(churn_counts)
    print(f"\nTotal customers: {total_customers:,}")
    print(f"Churned customers: {churned_customers:,}")
    print(f"Overall churn rate: {churn_rate:.2f}%")

    print("\n" + "=" * 58)
    print("CHURN RATE BY CUSTOMER SEGMENT")
    print("=" * 58)

    for column in CATEGORICAL_COLUMNS:
        if column in data.columns:
            print(f"\n--- {column} ---")
            print(churn_summary(data, column))


def run_tenure_analysis(data: pd.DataFrame) -> None:
    """Compare churn across tenure groups."""
    tenure_data = data.copy()
    tenure_data["TenureGroup"] = pd.cut(
        tenure_data["tenure"],
        bins=[-1, 24, 48, 72],
        labels=["0-24 months", "25-48 months", "49-72 months"],
        include_lowest=True,
    )

    print("\n" + "=" * 58)
    print("CHURN RATE BY TENURE GROUP")
    print("=" * 58)
    print(churn_summary(tenure_data, "TenureGroup"))


def create_charts(data: pd.DataFrame, output_dir: Path) -> None:
    """Save churn-rate charts for selected customer segments."""
    output_dir.mkdir(parents=True, exist_ok=True)

    for column in CHART_COLUMNS:
        if column not in data.columns:
            continue

        summary = churn_summary(data, column)
        ax = summary["churn_rate_pct"].plot(
            kind="bar",
            figsize=(9, 5),
            title=f"Customer Churn Rate by {column}",
        )
        ax.set_xlabel(column)
        ax.set_ylabel("Churn Rate (%)")
        ax.set_ylim(bottom=0)
        ax.tick_params(axis="x", rotation=20)
        ax.grid(axis="y", linestyle="--", alpha=0.35)

        plt.tight_layout()
        chart_path = output_dir / f"churn_rate_by_{column.lower()}.png"
        plt.savefig(chart_path, dpi=300, bbox_inches="tight")
        plt.close()
        print(f"Saved chart: {chart_path}")


def main() -> None:
    project_dir = Path(__file__).resolve().parent

    parser = argparse.ArgumentParser(
        description="Explore customer churn patterns in the Telco dataset."
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=project_dir / "data" / "telco_customer_churn.xlsx",
        help="Path to the Excel or CSV dataset.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=project_dir / "outputs",
        help="Directory for generated charts.",
    )
    args = parser.parse_args()

    data = load_data(args.data)
    print_data_overview(data)
    run_segment_analysis(data)
    run_tenure_analysis(data)
    create_charts(data, args.output)


if __name__ == "__main__":
    main()
