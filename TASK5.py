import requests
from bs4 import BeautifulSoup
import csv

# Website URL
url = "http://books.toscrape.com/"

# Get webpage
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Create CSV file
with open("products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    
    # Header
    writer.writerow(["Product Name", "Price", "Rating"])

    # Find all products
    products = soup.find_all("article", class_="product_pod")

    for product in products:
        # Extract data
        name = product.h3.a["title"]
        price = product.find("p", class_="price_color").text
        
        rating_class = product.find("p", class_="star-rating")["class"]
        rating = rating_class[1]

        # Write to CSV
        writer.writerow([name, price, rating])

print("Data successfully saved to products.csv")