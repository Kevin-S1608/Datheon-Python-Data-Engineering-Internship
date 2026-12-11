
import pandas as pd
from pathlib import Path


def extract_data():
    """
    Extract raw sales data from the CSV file.
    """

    # Locate the project directory
    project_dir = Path(__file__).resolve().parent.parent

    # Define the input CSV path
    file_path = project_dir / "data" / "raw_data.csv"

    try:
        # Read the CSV file
        data = pd.read_csv(file_path)

        print("DATA EXTRACTION SUCCESSFUL!")
        print(f"Records extracted: {len(data)}")

        return data

    except FileNotFoundError:
        print("ERROR: Raw data file not found.")
        raise

    except Exception as error:
        print(f"EXTRACTION FAILED: {error}")
        raise


if __name__ == "__main__":
    extracted_data = extract_data()
    print("\nExtracted Data:")
    print(extracted_data)
