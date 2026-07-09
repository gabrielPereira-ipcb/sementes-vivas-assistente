import requests
from bs4 import BeautifulSoup



category_url = "https://sementesvivas.bio/product-category/horticolas/horticolas-de-fruto/tomate/"
r = requests.get(category_url)
soup = BeautifulSoup(r.text, 'lxml')

links = soup.find_all("a", href=True)

products_urls = []

for a in links:
    href = a ["href"]
    if "/produto/" in href and href not in products_urls:
        products_urls.append(href)


print(len(products_urls))
for u in products_urls[:10]:
    print(u)