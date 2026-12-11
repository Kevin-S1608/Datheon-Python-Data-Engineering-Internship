
def transform_data(data):
    """
    Clean and transform the extracted sales data.
    """

    print("\nSTARTING DATA TRANSFORMATION...")

    # Create a copy to preserve the original dataset
    data = data.copy()

    original_count = len(data)

    # Remove duplicate records
    data = data.drop_duplicates()

    # Remove records with missing values
    data = data.dropna()

    # Convert columns to appropriate data types
    data["order_id"] = pd.to_numeric(data["order_id"], errors="coerce")
    data["quantity"] = pd.to_numeric(data["quantity"], errors="coerce")
    data["unit_price"] = pd.to_numeric(data["unit_price"], errors="coerce")

    # Remove records with invalid numeric values
    data = data.dropna(
        subset=["order_id", "quantity", "unit_price"]
    )

    # Keep only positive quantities and prices
    data = data[
        (data["quantity"] > 0) &
        (data["unit_price"] > 0)
    ]

    # Convert order dates
    data["order_date"] = pd.to_datetime(
        data["order_date"], errors="coerce"
    )

    data = data.dropna(subset=["order_date"])

    # Calculate total sales
    data["total_amount"] = (
        data["quantity"] * data["unit_price"]
    )

    # Standardize text columns
    data["customer_name"] = data["customer_name"].str.strip()
    data["product"] = data["product"].str.strip()
    data["region"] = data["region"].str.strip()

    # Reset row indexes
    data = data.reset_index(drop=True)

    print("DATA TRANSFORMATION SUCCESSFUL!")
    print(f"Original records: {original_count}")
    print(f"Final records: {len(data)}")
    print(f"Records removed: {original_count - len(data)}")

    return data


# Import pandas
import pandas as pd
