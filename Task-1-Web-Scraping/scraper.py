
import requests
from bs4 import BeautifulSoup
import csv
import json
import os

BASE_URL = "https://books.toscrape.com/"

def scrape_books():
    books = []
    page = 1

    while True:
        url = f"{BASE_URL}catalogue/page-{page}.html"

        print(f"Scraping page {page}...")

        response = requests.get(url, timeout=15)

        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        book_items = soup.select("article.product_pod")

        if not book_items:
            break

        for item in book_items:
            title = item.h3.a["title"]
            price = item.select_one(".price_color").get_text(strip=True)
            availability = item.select_one(
                ".availability"
            ).get_text(strip=True)

            rating = item.select_one(".star-rating")["class"][1]

            books.append({
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating
            })

        page += 1

    return books


def save_data(books):
    os.makedirs("data", exist_ok=True)

    with open("data/books.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=books[0].keys())
        writer.writeheader()
        writer.writerows(books)

    with open("data/books.json", "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    scraped_books = scrape_books()

    if scraped_books:
        save_data(scraped_books)
        print(f"\nSuccessfully scraped {len(scraped_books)} books!")
        print("CSV and JSON files saved inside the data folder.")
    else:
        print("No books were scraped. Please check the connection.")
