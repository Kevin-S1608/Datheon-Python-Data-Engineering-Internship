
import sqlite3
from pathlib import Path


def load_data(data):
    """
    Load transformed sales data into an SQLite database.
    """

    project_dir = Path(__file__).resolve().parent.parent
    database_dir = project_dir / "database"
    database_dir.mkdir(exist_ok=True)

    database_path = database_dir / "sales.db"

    connection = sqlite3.connect(database_path)

    try:
        cursor = connection.cursor()

        # Create the sales table if it does not exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                order_id INTEGER PRIMARY KEY,
                customer_name TEXT NOT NULL,
                product TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                unit_price REAL NOT NULL,
                order_date TEXT NOT NULL,
                region TEXT NOT NULL,
                total_amount REAL NOT NULL
            )
        """)

        # Prepare records for insertion
        records = [
            (
                int(row.order_id),
                row.customer_name,
                row.product,
                int(row.quantity),
                float(row.unit_price),
                row.order_date.strftime("%Y-%m-%d"),
                row.region,
                float(row.total_amount)
            )
            for row in data.itertuples(index=False)
        ]

        # Insert or update records using order_id
        cursor.executemany("""
            INSERT INTO sales (
                order_id, customer_name, product,
                quantity, unit_price, order_date,
                region, total_amount
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(order_id) DO UPDATE SET
                customer_name = excluded.customer_name,
                product = excluded.product,
                quantity = excluded.quantity,
                unit_price = excluded.unit_price,
                order_date = excluded.order_date,
                region = excluded.region,
                total_amount = excluded.total_amount
        """, records)

        connection.commit()

        cursor.execute("SELECT COUNT(*) FROM sales")
        total_records = cursor.fetchone()[0]

        print("\nDATA LOADING SUCCESSFUL!")
        print(f"Records processed: {len(records)}")
        print(f"Total records in database: {total_records}")

        return total_records

    except Exception:
        connection.rollback()
        print("DATABASE LOADING FAILED. Transaction rolled back.")
        raise

    finally:
        connection.close()
