from bs4 import BeautifulSoup
import requests
import random

url_tbs="https://books.toscrape.com"
send_req=requests.get(url_tbs)
prettify=BeautifulSoup(send_req.text, 'html.parser')
pods=prettify.find_all("article", class_="product_pod")
for book in pods:
    h3=book.find("h3")
    a_tag=h3.find("a")
    title=a_tag['title']

    price=book.find("p",class_="price_color").text
    print(f"The book '{title}' costs {price}.")
