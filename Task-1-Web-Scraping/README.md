# 📂 Python Web Scraping and Data Extraction

A Python web scraping project that collects book information from [Books to Scrape](https://books.toscrape.com/), a practice website built for learning web scraping.

The scraper navigates through the catalogue pages, extracts structured book details, and exports the collected records into CSV and JSON files.

## ✨ Features

- ✨ Scrapes book titles, prices, ratings, and availability.
- ✨ Handles multi-page catalogue navigation.
- ✨ Uses a reusable Requests session with a timeout.
- ✨ Handles request errors gracefully.
- ✨ Parses webpage content with BeautifulSoup.
- ✨ Exports the results to CSV and JSON formats.

## ✨ Technologies Used

- ✨ **Python** — core programming language
- ✨ **Requests** — sending HTTP requests
- ✨ **BeautifulSoup4** — HTML parsing
- ✨ **CSV and JSON** — structured data export

## 📁 Project Structure

```text
Datheon-Web-Scraping/
├── data/
│   ├── books.csv
│   └── books.json
├── screenshots/
│   ├── screenshot-1.jpg
│   ├── screenshot-2.jpg
│   └── screenshot-3.jpg
├── scraper.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Getting Started

### ✨ 1. Clone the repository

```bash
git clone https://github.com/Kevin-S1608/Datheon-Web-Scraping.git
cd Datheon-Web-Scraping
```

### ✨ 2. Create and activate a virtual environment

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

### 🚀 4. Run the scraper

```bash
python scraper.py
```

## 📊 Output

The project collected **1,000 book records** and generated:

- ✨ `data/books.csv`
- ✨ `data/books.json`

Each record includes the book title, price, availability, and rating.

## 🖥️ Project Screenshots

### 🚀 1. Scraper Execution

![Scraper execution](screenshots/screenshot-1.jpg)

### 🖥️ 2. Scraped Data Preview

![Scraped data preview](screenshots/screenshot-2.jpg)

### 📊 3. Generated Output Files

![Generated output files](screenshots/screenshot-3.jpg)

## ✨ Learning Outcomes

- ✨ Understanding HTTP requests and responses.
- ✨ Extracting information from HTML pages.
- ✨ Working with pagination.
- ✨ Handling request failures.
- ✨ Saving structured data in CSV and JSON formats.

## ⚠️ Disclaimer

This project uses [Books to Scrape](https://books.toscrape.com/), a website intended for educational web scraping practice.
