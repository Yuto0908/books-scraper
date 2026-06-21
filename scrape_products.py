import requests
from bs4 import BeautifulSoup
import csv

def scrape_products(url, output_csv):
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    items = soup.select(".item")  # 架空のクラス

    data = []
    for item in items:
        name = item.select_one(".name").get_text(strip=True)
        price = item.select_one(".price").get_text(strip=True)
        data.append({"name": name, "price": price})

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "price"])
        writer.writeheader()
        writer.writerows(data)

# 実行例（動作確認にはURLを変えてOK）
# scrape_products("https://example.com/products", "products.csv")
