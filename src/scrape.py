import requests
from bs4 import BeautifulSoup
import time
import json


def scrape_product(url):
    
    r = requests.get(url)

    soup = BeautifulSoup(r.text, 'lxml')

    tab = soup.find("div", id="tabs-list-description")
    descricao = tab.get_text(separator=" ", strip=True) if tab else ""


    product = {
        "nome": soup.find("h1", class_="product_title").get_text(strip=True),
        "preco": soup.find("p", class_="price").get_text(strip=True),
        "descricao": descricao,
        "url": url,
    }
    return product


category_url = "https://sementesvivas.bio/product-category/horticolas/horticolas-de-fruto/tomate/"
#r = requests.get(category_url)
soup = BeautifulSoup(requests.get(category_url).text, 'lxml')

#links = soup.find_all("a", href=True)

products_urls = []

for a in soup.find_all("a", href= True):
    href = a ["href"]
    if "/produto/" in href and href not in products_urls:
        products_urls.append(href)


print("Encontrei", len(products_urls), " produtos. A raspar...")

catalogo = []
for url in products_urls:
    try:
        produto = scrape_product(url)
        catalogo.append(produto)
        print(" ok: ", produto["nome"])
    except Exception as e:
        print(" falhou:", url, "->", e)
    time.sleep(1)

print("Total raspado: ", len(catalogo))

with open ("data/catalogo.json", 'w' , encoding="utf-8") as f:
    json.dump(catalogo, f, ensure_ascii=False, indent=2)

print("Guardado em data/catalogo.json")


