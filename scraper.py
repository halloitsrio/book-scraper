import requests
from bs4 import BeautifulSoup
import csv

# define global vers
books = []

# loop to scrape all pages

for page in range(1, 51) :

    # set up bs4 to scrape from url
    url = "https://books.toscrape.com/catalogue/page-" + str(page) + ".html"
    response = requests.get(url)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    # scrape and store
    for article in soup.find_all("article", class_="product_pod"):
        title = article.h3.a["title"]
        price = article.find("p", class_="price_color").text.strip()
        books.append({"title": title, "price": price})
    
    print(f"Scraped books from page {page}")


#save data to csv
with open("books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price"])
    writer.writeheader()
    writer.writerows(books)

print(f"Saved {len(books)} books to books.csv")
print (f"Saving complete! Check out books.csv")