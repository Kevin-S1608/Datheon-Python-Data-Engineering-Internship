# 🔄 Automated Data Cleaning & Schema Validation Pipeline

A Python and Pandas project developed as part of the **Datheon Python for Data Engineering & Automation Internship**.

This project demonstrates an end-to-end data cleaning workflow: generating a reproducible raw dataset, correcting inconsistent values, removing invalid records, validating the schema, and producing a data quality report.

## ✨ Key Features

- ✨ Reproducible generation of a sample transaction dataset.
- ✨ Handles missing customer names and email values.
- ✨ Standardizes date formats and currency values.
- ✨ Detects and removes duplicate records.
- ✨ Identifies invalid dates, amounts, and quantities.
- ✨ Enforces expected column data types.
- ✨ Validates the final dataset for missing values and duplicate transaction IDs.
- ✨ Exports a cleaned CSV file and a detailed text report.

## ✨ Technologies Used

- ✨ **Python** — application logic
- ✨ **Pandas** — data manipulation, cleaning, and validation
- ✨ **CSV** — raw and cleaned dataset storage

## 📁 Project Structure

```text
Datheon-Data-Cleaning/
├── data/
│   ├── raw_dataset.csv
│   └── cleaned_dataset.csv
├── reports/
│   └── data_quality_report.txt
├── screenshots/
│   ├── terminal-output.jpg
│   ├── data-cleaning-process-1.jpg
│   ├── data-cleaning-process-2.jpg
│   ├── data-cleaning-process-3.jpg
│   ├── data-cleaning-process-4.jpg
│   ├── data-quality-report.jpg
│   └── cleaned-dataset.jpg
├── generate_dataset.py
├── cleaning.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Getting Started

### ✨ 1. Clone the repository

```bash
git clone https://github.com/Kevin-S1608/Datheon-Data-Cleaning.git
cd Datheon-Data-Cleaning
```

### ✨ 2. Create and activate a virtual environment (recommended)

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### ✨ 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 📂 4. Generate the raw dataset

```bash
python generate_dataset.py
```

This recreates the 21-row sample transaction dataset in `data/raw_dataset.csv`.

### 🔄 5. Run the cleaning pipeline

```bash
python cleaning.py
```

The cleaned dataset and quality report are generated in the `data/` and `reports/` folders.

## 📊 Data Quality Results

| Metric | Result |
|---|---:|
| Original records | 21 |
| Duplicate records removed | 1 |
| Invalid dates detected | 1 |
| Invalid amounts detected | 1 |
| Invalid quantities detected | 1 |
| Invalid records removed | 2 |
| Final cleaned records | 18 |
| Remaining missing values | 0 |
| Duplicate transaction IDs | 0 |
| Final schema validation | Passed |

The pipeline also verifies the expected column data types before saving the final output.

## 📊 Output Files

- ✨ `data/raw_dataset.csv` — reproducible input dataset.
- ✨ `data/cleaned_dataset.csv` — cleaned and validated dataset.
- ✨ `reports/data_quality_report.txt` — generated data quality summary.

## 🖥️ Project Screenshots

### 🚀 1. Terminal Execution
![Terminal execution](screenshots/terminal-output.jpg)

### 🔄 2. Data Cleaning Process
![Data cleaning process 1](screenshots/data-cleaning-process-1.jpg)

![Data cleaning process 2](screenshots/data-cleaning-process-2.jpg)

![Data cleaning process 3](screenshots/data-cleaning-process-3.jpg)

![Data cleaning process 4](screenshots/data-cleaning-process-4.jpg)

### 📂 3. Data Quality Report
![Data quality report](screenshots/data-quality-report.jpg)

### 📂 4. Final Cleaned Dataset
![Cleaned dataset](screenshots/cleaned-dataset.jpg)

## ✨ Learning Outcomes

- ✨ Building a reproducible data preparation workflow.
- ✨ Cleaning inconsistent and missing values with Pandas.
- ✨ Handling duplicate and invalid records.
- ✨ Applying schema and data type validation.
- ✨ Generating automated data quality reports.

---

**Developed as part of the Datheon Python for Data Engineering & Automation Internship.**
