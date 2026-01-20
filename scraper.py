import requests
import csv
import time
from bs4 import BeautifulSoup
from config import BASE_URL, START_URL, HEADERS

def get_page(url):
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    time.sleep(1)
    return response.text

def scrape_books():
    books = []

    for page in range(1, 6):  # first 5 pages
        print(f"Scraping page {page}")
        html = get_page(START_URL.format(page))
        soup = BeautifulSoup(html, "html.parser")

        articles = soup.select("article.product_pod")

        for book in articles:
            title = book.h3.a["title"]
            price = book.select_one(".price_color").text
            image = book.select_one("img")["src"]

            books.append({
                "title": title,
                "price": price,
                "image_url": BASE_URL + image.replace("../", "")
            })

    save_csv(books)

def save_csv(data):
    with open("output/books.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

if __name__ == "__main__":
    scrape_books()