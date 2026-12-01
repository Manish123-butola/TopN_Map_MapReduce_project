import pandas as pd
import random
from pathlib import Path

random.seed(42)

products = {
    "Laptop": 55000,
    "Smartphone": 25000,
    "Headphones": 2000,
    "Keyboard": 1200,
    "Mouse": 500,
    "Monitor": 12000,
    "Smartwatch": 5000,
    "Tablet": 18000,
    "Speaker": 3000,
    "Power Bank": 1500
}

data = []

for order_id in range(1, 10001):
    product = random.choice(list(products.keys()))
    quantity = random.randint(1, 10)

    data.append({
        "OrderID": order_id,
        "Product": product,
        "Quantity": quantity,
        "Price": products[product]
    })

df = pd.DataFrame(data)

output_path = Path(__file__).parent / "dataset" / "sales.csv"
df.to_csv(output_path, index=False)

print("Dataset generated successfully!")
print("Total transactions:", len(df))
print("Saved at:", output_path)
print(df.head(10))