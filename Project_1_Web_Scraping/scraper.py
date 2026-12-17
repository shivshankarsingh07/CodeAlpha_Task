
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import time

BASE_URL = "https://books.toscrape.com/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

RATINGS = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

books_data = []

os.makedirs("dataset", exist_ok=True)


def scrape_books():
    session = requests.Session()
    session.headers.update(HEADERS)

    current_url = BASE_URL
    page = 1

    print("Starting Web Scraping Project...")

    while current_url:
        print(f"Scraping page {page}...")

        try:
            response = session.get(current_url, timeout=20)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            books = soup.select("article.product_pod")

            if not books:
                print("No books found.")
                break

            for book in books:
                title_tag = book.select_one("h3 a")
                price_tag = book.select_one("p.price_color")
                stock_tag = book.select_one("p.instock.availability")
                rating_tag = book.select_one("p.star-rating")

                title = title_tag.get("title", "") if title_tag else ""

                price = price_tag.get_text(strip=True) if price_tag else ""

                # Clean price
                clean_price = (
                    price.replace("Â", "")
                    .replace("£", "")
                    .replace("Ã‚", "")
                    .strip()
                )

                try:
                    numeric_price = float(clean_price)
                except ValueError:
                    numeric_price = None

                availability = (
                    stock_tag.get_text(strip=True)
                    if stock_tag else "Unknown"
                )

                rating = "Not Rated"

                if rating_tag:
                    for value in rating_tag.get("class", []):
                        if value in RATINGS:
                            rating = RATINGS[value]
                            break

                product_url = ""

                if title_tag:
                    product_url = urljoin(
                        current_url,
                        title_tag.get("href", "")
                    )

                books_data.append({
                    "Book Title": title,
                    "Price": f"£{numeric_price:.2f}" if numeric_price is not None else "",
                    "Price (£)": numeric_price,
                    "Rating": rating,
                    "Availability": availability,
                    "Product URL": product_url
                })

            next_page = soup.select_one("li.next a")

            if next_page:
                current_url = urljoin(
                    current_url,
                    next_page.get("href")
                )
                page += 1
                time.sleep(0.5)
            else:
                current_url = None

        except requests.RequestException as error:
            print("Website request failed:", error)
            break

    session.close()


def save_dataset():
    if not books_data:
        print("No data collected. Dataset not generated.")
        return

    df = pd.DataFrame(books_data)

    df["Price"] = df["Price"].str.replace(
    "Â", "", regex=False
)

    df.drop_duplicates(
        subset=["Book Title", "Product URL"],
        inplace=True
    )

    df.reset_index(drop=True, inplace=True)

    df["Book Title"] = df["Book Title"].str.strip()
    df["Availability"] = df["Availability"].str.strip()

    df.to_csv("dataset/books_dataset.csv", index=False)
    df.to_excel("dataset/books_dataset.xlsx", index=False)

    print("\n========== PROJECT SUMMARY ==========")
    print("Total books:", len(df))
    print("Total columns:", len(df.columns))

    print("\nDataset Preview:")
    print(df.head(5).to_string(index=False))

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nProject completed successfully!")
    print("CSV and Excel files generated.")


if __name__ == "__main__":
    scrape_books()
    save_dataset()


