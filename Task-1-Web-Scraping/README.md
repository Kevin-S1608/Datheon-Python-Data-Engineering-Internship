# Web Scraping and Data Extraction using Python

## Project Overview
A Python-based web scraping project that extracts book information from [Books to Scrape](https://books.toscrape.com/), a website designed for practicing web scraping.

The scraper navigates multiple pages, collects structured book information, and exports the results into CSV and JSON formats.

## Features
- Extracts book titles, prices, ratings, and availability.
- Supports multi-page scraping.
- Uses Requests to retrieve webpage content.
- Uses BeautifulSoup to parse HTML.
- Exports scraped records into CSV and JSON files.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- CSV
- JSON

## Project Structure

```text
Task-1-Web-Scraping/
├── data/
│   ├── books.csv
│   └── books.json
├── scraper.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository.
2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the environment.

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python scraper.py
```

## Output

The scraper successfully collected **1,000 book records** and generated:

- `data/books.csv`
- `data/books.json`

Each record contains the book title, price, availability, and rating.

## Learning Outcomes

- Understanding HTTP requests.
- Extracting information from HTML.
- Working with pagination.
- Processing structured data.
- Exporting datasets using CSV and JSON.

## Disclaimer

This project uses Books to Scrape, a website intended for educational web scraping practice.
