# Automated Data Cleaning & Schema Transformation

A Python-based data cleaning project developed as part of the **Datheon Python for Data Engineering & Automation Internship**.

## Project Overview

Raw datasets often contain missing values, duplicate records, inconsistent date formats, mixed currency representations, and invalid entries. This project automates the cleaning and validation process using Python and Pandas to produce a structured, reliable dataset.

## Key Features

- Handles missing customer names and email values.
- Normalizes currency values into numeric amounts.
- Converts different date formats into a consistent format.
- Identifies and removes duplicate records.
- Detects invalid dates, amounts, and quantities.
- Validates the dataset schema and column data types.
- Generates a cleaned CSV file and data quality report.

## Technologies Used

- Python
- Pandas
- CSV

## Project Structure

```text
Task-2-Data-Cleaning/
├── data/
│   ├── raw_dataset.csv
│   └── cleaned_dataset.csv
├── reports/
│   └── data_quality_report.txt
├── generate_dataset.py
├── cleaning.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

1. Clone or download this project.
2. Install the dependencies:

```bash
pip install -r requirements.txt
```

3. Generate the raw dataset:

```bash
python generate_dataset.py
```

4. Run the automated cleaning process:

```bash
python cleaning.py
```

## Results

| Metric | Result |
|---|---:|
| Original records | 21 |
| Duplicate records removed | 1 |
| Invalid records removed | 2 |
| Final records | 18 |
| Remaining missing values | 0 |
| Duplicate transaction IDs | 0 |
| Data quality validation | Passed |

## Output Files

- `data/cleaned_dataset.csv` — Final cleaned dataset.
- `reports/data_quality_report.txt` — Detailed cleaning statistics and validation results.

## Outcome

Successfully implemented an automated data cleaning pipeline that transforms inconsistent raw data into a clean, structured dataset with validated column types and improved data quality.

---

**Developed as part of the Datheon Python for Data Engineering & Automation Internship.**