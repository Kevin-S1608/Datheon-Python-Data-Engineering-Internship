# ⚙️ Automated ETL Pipeline

### Datheon — Python for Data Engineering & Automation Internship

An end-to-end Python data engineering project that extracts raw sales data, cleans and transforms records, loads the processed data into SQLite, and generates timestamped sales reports.

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas)](https://pandas.pydata.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)](https://www.sqlite.org/)
[![Status](https://img.shields.io/badge/Status-Completed-success)]()

## ✨ Project Highlights

- 📥 Extracts sales records from CSV using Pandas.
- 🧹 Removes duplicates and missing/invalid values, converts data types, and calculates total sales.
- 🗄️ Loads processed records into an SQLite database.
- 📊 Generates timestamped sales reports.
- 📝 Records pipeline activity in execution logs.
- ⏰ Includes a daily scheduler configured for 09:00 AM.

## 🔄 ETL Workflow

| Stage | What happens |
|---|---|
| 1️⃣ Extract | Reads the raw sales dataset from CSV. |
| 2️⃣ Transform | Cleans and validates records, standardizes fields, and calculates `total_amount`. |
| 3️⃣ Load | Stores the processed records in SQLite. |
| 4️⃣ Report | Generates a sales report in CSV format. |

## 📸 Project Evidence

The following screenshots show the key outputs and successful execution of the project.

### ⭐ Complete ETL Pipeline
![Complete ETL pipeline execution](Screenshots/03-complete-etl-pipeline.png)

### 📊 Generated Sales Report
![Generated sales report](Screenshots/04-generated-sales-report.png)

### 🗄️ Database Loading
![Database loading evidence](Screenshots/05-database-loading.png)

### ⏰ Scheduler Execution
![Scheduler execution](Screenshots/08-scheduler-execution.png)

<details>
<summary><strong>View all supporting screenshots (project setup, input data, transformation and logs)</strong></summary>

#### 01 — Project Structure
![Project structure](Screenshots/01-project-structure.png)

#### 02 — Raw Dataset
![Raw dataset](Screenshots/02-raw-dataset.png)

#### 06 — Data Transformation
![Data transformation](Screenshots/06-data-transformation.png)

#### 07 — Execution Logs
![Execution logs](Screenshots/07-execution-logs.png)

</details>

## 🧰 Tech Stack

- **Language:** Python 3.11
- **Data processing:** Pandas
- **Database:** SQLite
- **Automation:** Schedule
- **Other:** CSV, Python Logging

## 🗂️ Project Structure

```text
Datheon-Automated-ETL-Pipeline/
├── data/
│   └── raw_data.csv
├── database/
│   └── sales.db
├── logs/
│   └── pipeline.log
├── reports/
│   └── sales_report_*.csv
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── pipeline.py
│   ├── report.py
│   └── scheduler.py
├── main.py
├── requirements.txt
└── README.md
```

## 🚀 Setup & Run

```bash
git clone https://github.com/Kevin-S1608/Datheon-Automated-ETL-Pipeline.git
cd Datheon-Automated-ETL-Pipeline
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\\venv\\Scripts\\Activate.ps1
```

Install dependencies and run the ETL pipeline:

```bash
pip install -r requirements.txt
python main.py
```

Start the scheduler using the scheduler module:

```bash
python -m src.scheduler
```

The scheduler is configured to run the ETL pipeline daily at 09:00 AM while the process remains active.

## 📈 Sample Execution Results

| Metric | Result |
|---|---:|
| Records extracted | 10 |
| Records transformed | 10 |
| Records loaded | 10 |
| Total quantity sold | 29 |
| Total revenue | ₹214,600 |
| Unique order IDs | 10 |

### Regional Revenue

| Region | Revenue |
|---|---:|
| Chennai | ₹130,000 |
| Bangalore | ₹64,000 |
| Hyderabad | ₹15,700 |
| Coimbatore | ₹4,900 |

## 🎓 Internship Details

- **Organization:** Datheon
- **Program:** Python for Data Engineering & Automation Internship
- **Internship ID:** DT-2026-4V72U
- **Project:** Automated ETL Pipeline

---

Created by **S Kevin Sundar**
