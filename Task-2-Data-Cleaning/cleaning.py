
import pandas as pd
import os
from datetime import datetime

# -----------------------------------------
# 1. FILE PATHS AND EXPECTED SCHEMA
# -----------------------------------------

INPUT_FILE = "data/raw_dataset.csv"
OUTPUT_FILE = "data/cleaned_dataset.csv"
REPORT_FILE = "reports/data_quality_report.txt"

EXPECTED_COLUMNS = [
    "Transaction_ID",
    "Customer_Name",
    "Email",
    "Transaction_Date",
    "Amount",
    "Quantity"
]


# -----------------------------------------
# 2. DATE NORMALIZATION FUNCTION
# -----------------------------------------

def parse_date(value):

    if pd.isna(value):
        return pd.NaT

    date_formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%Y/%m/%d",
        "%B %d, %Y",
        "%d-%m-%Y"
    ]

    for date_format in date_formats:
        try:
            return datetime.strptime(
                str(value).strip(),
                date_format
            )
        except ValueError:
            continue

    return pd.NaT


# -----------------------------------------
# 3. MAIN DATA CLEANING FUNCTION
# -----------------------------------------

def clean_data():

    print("Starting automated data cleaning...\n")

    # Load raw dataset
    df = pd.read_csv(INPUT_FILE)

    original_count = len(df)

    report = []

    report.append("AUTOMATED DATA CLEANING REPORT")
    report.append("=" * 45)
    report.append(f"Original records: {original_count}")

    # -------------------------------------
    # STEP 1: SCHEMA VALIDATION
    # -------------------------------------

    missing_columns = [
        col for col in EXPECTED_COLUMNS
        if col not in df.columns
    ]

    unexpected_columns = [
        col for col in df.columns
        if col not in EXPECTED_COLUMNS
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if unexpected_columns:
        report.append(
            f"Unexpected columns detected: {unexpected_columns}"
        )

    df = df[EXPECTED_COLUMNS].copy()

    report.append("Initial schema validation: PASSED")

    # -------------------------------------
    # STEP 2: REMOVE DUPLICATES
    # -------------------------------------

    duplicates = int(df.duplicated().sum())

    df = df.drop_duplicates()

    report.append(
        f"Duplicate records removed: {duplicates}"
    )

    # -------------------------------------
    # STEP 3: CLEAN CUSTOMER NAMES
    # -------------------------------------

    df["Customer_Name"] = (
        df["Customer_Name"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.title()
    )

    # -------------------------------------
    # STEP 4: NORMALIZE EMAIL ADDRESSES
    # -------------------------------------

    df["Email"] = (
        df["Email"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    df.loc[
        df["Email"].isin(["", "unknown", "nan"]),
        "Email"
    ] = "Not Provided"

    # -------------------------------------
    # STEP 5: NORMALIZE DATES
    # -------------------------------------

    df["Transaction_Date"] = (
        df["Transaction_Date"].apply(parse_date)
    )

    invalid_dates = int(
        df["Transaction_Date"].isna().sum()
    )

    # -------------------------------------
    # STEP 6: NORMALIZE CURRENCY
    # -------------------------------------

    df["Amount"] = (
        df["Amount"]
        .fillna("")
        .astype(str)
        .str.replace(r"[₹,]", "", regex=True)
        .str.replace(r"(?i)INR", "", regex=True)
        .str.strip()
    )

    df["Amount"] = pd.to_numeric(
        df["Amount"],
        errors="coerce"
    )

    invalid_amounts = int(
        df["Amount"].isna().sum()
    )

    # -------------------------------------
    # STEP 7: CONVERT QUANTITY
    # -------------------------------------

    df["Quantity"] = pd.to_numeric(
        df["Quantity"],
        errors="coerce"
    )

    invalid_quantities = int(
        (
            df["Quantity"].isna()
            | (df["Quantity"] <= 0)
        ).sum()
    )

    # -------------------------------------
    # STEP 8: REMOVE INVALID RECORDS
    # -------------------------------------

    before_validation = len(df)

    df = df.dropna(
        subset=[
            "Transaction_ID",
            "Transaction_Date",
            "Amount",
            "Quantity"
        ]
    )

    df = df[df["Quantity"] > 0].copy()

    removed_invalid = (
        before_validation - len(df)
    )

    # -------------------------------------
    # STEP 9: ENFORCE DATA TYPES
    # -------------------------------------

    df["Transaction_ID"] = df[
        "Transaction_ID"
    ].astype("string")

    df["Customer_Name"] = df[
        "Customer_Name"
    ].astype("string")

    df["Email"] = df[
        "Email"
    ].astype("string")

    df["Transaction_Date"] = (
        df["Transaction_Date"]
        .dt.strftime("%Y-%m-%d")
        .astype("string")
    )

    df["Amount"] = df["Amount"].astype("float64")

    df["Quantity"] = df["Quantity"].astype("int64")

    # -------------------------------------
    # STEP 10: FINAL SCHEMA VALIDATION
    # -------------------------------------

    expected_types = {
        "Transaction_ID": "string",
        "Customer_Name": "string",
        "Email": "string",
        "Transaction_Date": "string",
        "Amount": "float",
        "Quantity": "integer"
    }

    for column, expected_type in expected_types.items():

        if expected_type == "string":
            valid = pd.api.types.is_string_dtype(
                df[column]
            )

        elif expected_type == "float":
            valid = pd.api.types.is_float_dtype(
                df[column]
            )

        elif expected_type == "integer":
            valid = pd.api.types.is_integer_dtype(
                df[column]
            )

        else:
            valid = False

        if not valid:
            raise TypeError(
                f"{column}: Expected {expected_type}, "
                f"got {df[column].dtype}"
            )

    # -------------------------------------
    # STEP 11: FINAL DATA QUALITY CHECKS
    # -------------------------------------

    remaining_nulls = int(
        df.isna().sum().sum()
    )

    if remaining_nulls > 0:
        raise ValueError(
            "Missing values remain in cleaned dataset."
        )

    duplicate_ids = int(
        df["Transaction_ID"].duplicated().sum()
    )

    if duplicate_ids > 0:
        raise ValueError(
            "Duplicate transaction IDs remain."
        )

    # -------------------------------------
    # STEP 12: SAVE CLEANED DATASET
    # -------------------------------------

    os.makedirs("data", exist_ok=True)
    os.makedirs("reports", exist_ok=True)

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    # -------------------------------------
    # STEP 13: GENERATE QUALITY REPORT
    # -------------------------------------

    report.extend([
        f"Invalid dates detected: {invalid_dates}",
        f"Invalid amounts detected: {invalid_amounts}",
        f"Invalid quantities detected: {invalid_quantities}",
        f"Invalid records removed: {removed_invalid}",
        f"Final records: {len(df)}",
        f"Records removed in total: {original_count - len(df)}",
        f"Remaining missing values: {remaining_nulls}",
        f"Duplicate transaction IDs: {duplicate_ids}",
        "",
        "FINAL COLUMN DATA TYPES",
        "-" * 35,
        str(df.dtypes),
        "",
        "FINAL DATA QUALITY VALIDATION: PASSED",
        "DATA CLEANING STATUS: SUCCESS"
    ])

    with open(
        REPORT_FILE,
        "w",
        encoding="utf-8"
    ) as file:
        file.write("\n".join(report))

    # -------------------------------------
    # STEP 14: DISPLAY RESULTS
    # -------------------------------------

    print("=" * 45)
    print("DATA CLEANING COMPLETED SUCCESSFULLY!")
    print("=" * 45)

    print(f"Original records: {original_count}")
    print(f"Duplicate records removed: {duplicates}")
    print(f"Invalid dates detected: {invalid_dates}")
    print(f"Invalid amounts detected: {invalid_amounts}")
    print(f"Invalid quantities detected: {invalid_quantities}")
    print(f"Invalid records removed: {removed_invalid}")
    print(f"Final records: {len(df)}")
    print(f"Remaining missing values: {remaining_nulls}")

    print("\nCleaned Dataset Preview:")
    print(df.head().to_string(index=False))

    print("\nGenerated Files:")
    print(f"1. {OUTPUT_FILE}")
    print(f"2. {REPORT_FILE}")

    print("\nAll validation checks passed!")


# -----------------------------------------
# 15. PROGRAM EXECUTION
# -----------------------------------------

if __name__ == "__main__":
    clean_data()
