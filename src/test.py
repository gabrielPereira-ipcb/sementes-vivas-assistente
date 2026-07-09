import requests
from bs4 import BeautifulSoup

def scrape_product(url):
    
    r = requests.get(url)

    soup = BeautifulSoup(r.text, 'lxml')

    product = {
        "nome": soup.find("h1", class_="product_title").get_text(strip=True),
        "preco": soup.find("p", class_="price").get_text(strip=True),
        "descricao": soup.find('div', class_='woocommerce-product-details__short-description').get_text(strip=True),
        "url": url,
    }
    return product

url = "https://sementesvivas.bio/produto/tomate-black-cherry/"
print(scrape_product(url))