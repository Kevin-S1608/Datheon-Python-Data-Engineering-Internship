
import sqlite3
import pandas as pd
from pathlib import Path
from datetime import datetime


def generate_report():
    """Generate a sales summary report from the SQLite database."""

    project_dir = Path(__file__).resolve().parent.parent

    database_path = project_dir / "database" / "sales.db"
    reports_dir = project_dir / "reports"
    reports_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_path = reports_dir / f"sales_report_{timestamp}.csv"

    connection = sqlite3.connect(database_path)

    try:
        # Retrieve all loaded sales records
        data = pd.read_sql_query(
            "SELECT * FROM sales",
            connection
        )

        if data.empty:
            print("No records available for reporting.")
            return None

        # Generate summary statistics
        total_orders = len(data)
        total_revenue = data["total_amount"].sum()
        total_quantity = data["quantity"].sum()

        # Generate region-wise revenue
        region_summary = (
            data.groupby("region")["total_amount"]
            .sum()
            .reset_index()
        )

        # Save detailed report
        data.to_csv(report_path, index=False)

        print("\n===================================")
        print("       SALES REPORT GENERATED")
        print("===================================")

        print(f"Total Orders: {total_orders}")
        print(f"Total Quantity Sold: {total_quantity}")
        print(f"Total Revenue: Rs. {total_revenue:,.2f}")

        print("\nRegion-wise Revenue:")
        print(region_summary.to_string(index=False))

        print(f"\nReport saved: {report_path}")

        return report_path

    finally:
        connection.close()


if __name__ == "__main__":
    generate_report()
