import requests
from bs4 import BeautifulSoup
import csv

data = []

for p in range(1,6):
    url =  f"http://books.toscrape.com/catalogue/page-{p}.html"

    res = requests.get(url)

    soup =BeautifulSoup(res.text,"html.parser")
    books = soup.find_all("article", class_ = "product_pod")


    for book in books:
     
      title = book.find("h3").find("a")["title"]
      price = book.find("p",class_="price_color").text
      link = book.find("h3").find("a")["href"]
      full_link = "http://books.toscrape.com/catalogue/" + link
      
      detal_res = requests.get(full_link)
      detal_soup = BeautifulSoup(detal_res.text,"html.parser")
      description_title = detal_soup.find("div", id="product_description")

      if description_title:
          description = description_title.find_next_sibling("p").get_text(strip=True)
      else:
          description = "説明なし"

      with open("detail.html", "w", encoding="utf-8") as f:
          f.write(detal_soup.prettify())
        
      data.append([title,price,description,full_link])

with open ("books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title","Price","Description", "Full Link"])
    writer.writerows(data)

import os
print(os.getcwd())

print(len(data))
print("CSV保存")

print(data[0])