import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

def fetch_url(url, retries=3):
    """Fetch URL with retry mechanism"""
    for i in range(retries):
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response
        except:
            time.sleep(2)
    return None

def scrape_books():
    """Scrape books from books.toscrape.com"""
    url = "http://books.toscrape.com/"
    response = fetch_url(url)
    
    if response is None:
        print("Failed to fetch the URL after retries")
        return pd.DataFrame()
    
    # Ensure proper UTF-8 encoding
    response.encoding = 'utf-8'
    soup = BeautifulSoup(response.text, "html.parser")
    
    books = []
    for book in soup.select("article.product_pod"):
        title = book.h3.a['title']
        price = book.select_one("p.price_color").text.strip()
        books.append({"title": title, "price": price})
    
    return pd.DataFrame(books)

# Optional: standalone test
if __name__ == "__main__":
    df = scrape_books()
    print(df.head())
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/books_raw.csv", index=False)
    print("Saved scraped data to data/raw/books_raw.csv")
