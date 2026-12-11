# 🚀 Automated ETL Pipeline

### Python for Data Engineering & Automation Internship — Datheon

An end-to-end automated ETL pipeline built using Python to extract raw sales data, clean and transform records, load structured data into an SQLite database, and generate automated sales reports.

## 🎯 Project Overview

This project demonstrates a complete Extract, Transform, Load (ETL) workflow with automated scheduling, database management, logging, and report generation.

The pipeline processes sales data from CSV files and stores the results in a structured SQLite database.

## ✨ Key Features

- 📥 **Data Extraction:** Reads raw sales records using Pandas.
- 🧹 **Data Transformation:** Handles missing values, duplicates, invalid records, and data type validation.
- 🗄️ **Database Loading:** Stores records in SQLite with batch insertion and UPSERT functionality.
- 🔄 **Transaction Safety:** Implements database commit and rollback.
- ⏰ **Task Scheduling:** Supports daily automated pipeline execution.
- 📊 **Automated Reporting:** Generates timestamped CSV sales reports.
- 📝 **Logging:** Maintains execution logs and error information.
- 🔁 **Duplicate Prevention:** Uses unique order IDs to prevent duplicate database records.

## 🏗️ Project Architecture

```text
Automated-ETL-Pipeline/
│
├── data/
│   └── raw_data.csv
│
├── database/
│   └── sales.db
│
├── logs/
│   └── pipeline.log
│
├── reports/
│   └── sales_report_*.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── pipeline.py
│   ├── scheduler.py
│   └── report.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ ETL Workflow

| Stage | Description |
|---|---|
| 1️⃣ Extract | Read raw CSV sales data |
| 2️⃣ Transform | Clean, validate and calculate sales |
| 3️⃣ Load | Store processed records in SQLite |
| 4️⃣ Report | Generate sales summaries and CSV reports |

## 🛠️ Technologies Used

- Python 3.11
- Pandas
- SQLite
- Schedule
- Logging
- CSV

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Kevin-S1608/Datheon-Python-Data-Engineering-Internship.git
```

Navigate to the project directory:

```bash
cd Task-3-Automated-ETL-Pipeline
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Execution

Run the complete ETL pipeline:

```bash
python main.py
```

Run explicitly:

```bash
python main.py --mode run
```

Start the daily scheduler:

```bash
python main.py --mode schedule
```

The scheduler executes the pipeline daily at 09:00 AM while the application is running.

## 📊 Sample Execution Results

| Metric | Result |
|---|---:|
| Records extracted | 10 |
| Records transformed | 10 |
| Records loaded | 10 |
| Total quantity sold | 29 |
| Total sales revenue | ₹214,600 |
| Unique order IDs | 10 |
| Duplicate order IDs | 0 |

### 📍 Region-wise Revenue

| Region | Revenue |
|---|---:|
| Chennai | ₹130,000 |
| Bangalore | ₹64,000 |
| Hyderabad | ₹15,700 |
| Coimbatore | ₹4,900 |

## 📂 Generated Outputs

- `database/sales.db` — Structured SQLite database.
- `logs/pipeline.log` — Pipeline execution logs.
- `reports/` — Timestamped sales reports.

## 🎓 Learning Outcomes

- Understanding end-to-end ETL architecture.
- Working with Pandas for data processing.
- Implementing SQLite database operations.
- Applying UPSERT and transaction management.
- Automating recurring Python workflows.
- Generating structured analytical reports.
- Implementing logging and error handling.

## 👨‍💻 Internship Information

**Organization:** Datheon  
**Program:** Python for Data Engineering & Automation Internship  
**Internship ID:** DT-2026-4V72U  
**Project:** Automated ETL Pipeline

---

⭐ Developed as part of my Datheon internship journey to strengthen practical skills in Python, Data Engineering, database management, and automation.

**Created by S Kevin Sundar**