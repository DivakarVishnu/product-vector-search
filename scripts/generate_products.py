import csv
import random

electronics = [
    "Apple iPhone 14", "Apple iPhone 14 Pro",
    "Samsung Galaxy S21", "Samzung Galaxy S21",
    "Sony WH-1000XM5 Headphones",
    "Dell Inspiron Laptop"
]

fashion = [
    "Nike Air Max Shoes", "Nike Airmax Shoes",
    "Adidas Running Shoes", "Levi's Blue Jeans"
]

groceries = [
    "Organic Basmati Rice 5kg",
    "Basmathi Rice 5kg",
    "Tata Salt 1kg",
    "Aashirvaad Atta 10kg"
]

all_products = electronics + fashion + groceries

with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "product_name"])

    for i in range(1, 501):
        writer.writerow([i, random.choice(all_products)])

print("✅ products.csv generated")
