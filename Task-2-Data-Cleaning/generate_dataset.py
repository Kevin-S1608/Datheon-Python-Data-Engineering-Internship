
import pandas as pd
import os

# Create the data directory if it doesn't exist
os.makedirs("data", exist_ok=True)

# Sample customer transaction data with intentional quality issues
data = {
    "Transaction_ID": [
        "T001", "T002", "T003", "T004", "T005",
        "T006", "T007", "T008", "T009", "T010",
        "T011", "T012", "T013", "T014", "T015",
        "T016", "T017", "T018", "T019", "T020"
    ],

    "Customer_Name": [
        "Kevin", "Aswathy", None, "Deepak", "Swetha",
        "Roshini", "Manav", "Kevin", "Ranjit", None,
        "Aswathy", "Deepak", "Swetha", "Roshini", "Manav",
        "Kevin", "Ranjit", "Deepak", "Aswathy", "Swetha"
    ],

    "Email": [
        "kevin@gmail.com", "aswathy@gmail.com", "unknown",
        "deepak@gmail.com", "swetha@gmail.com",
        "roshini@gmail.com", "manav@gmail.com",
        "kevin@gmail.com", "ranjit@gmail.com", None,
        "ASWATHY@gmail.com", "deepak@gmail.com",
        "swetha@gmail.com", "roshini@gmail.com",
        "manav@gmail.com", "kevin@gmail.com",
        "ranjit@gmail.com", "deepak@gmail.com",
        "aswathy@gmail.com", "swetha@gmail.com"
    ],

    "Transaction_Date": [
        "2026-01-10", "10/02/2026", "2026/03/15",
        "April 5, 2026", "2026-05-20", "21-06-2026",
        "2026/07/12", "2026-08-01", "09/09/2026",
        None, "2026-10-11", "12-11-2026",
        "2026/12/01", "December 5, 2026",
        "2026-12-08", "2026-01-10", "2026-02-15",
        "2026-03-20", "2026-04-10", "2026-05-15"
    ],

    "Amount": [
        "₹1,200", "1500", "INR 2,500", "₹3,000",
        "2000", "INR 1,800", "₹950", "1200",
        "₹2,200", None, "₹1,500", "2500",
        "INR 3,500", "₹4,000", "1800",
        "₹1,200", "₹2,100", "INR 2,800",
        "₹3,200", "₹2,600"
    ],

    "Quantity": [
        "2", "3", "1", "4", "2", "5", "1", "2",
        "3", "2", "4", "1", "2", "3", "5",
        "2", "3", "-1", "2", "4"
    ]
}

# Convert dictionary into a Pandas DataFrame
df = pd.DataFrame(data)

# Introduce an intentional duplicate record
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

# Save the raw dataset
df.to_csv("data/raw_dataset.csv", index=False)

print("Raw dataset generated successfully!")
print(f"Total records: {len(df)}")
print("\nDataset preview:")
print(df.head(10).to_string(index=False))

print("\nDataset information:")
print(df.info())
