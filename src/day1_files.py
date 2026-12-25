import csv
import json
from pathlib import Path

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Sample retail records (simulating a small vendor feed)
sample_products = [
    {"product_id": 101, "name": "Wireless Mouse", "category": "Electronics", "price": 799.0},
    {"product_id": 102, "name": "USB-C Hub", "category": "Electronics", "price": 1499.0},
    {"product_id": 103, "name": "Ceramic Mug", "category": "Home", "price": 299.0},
]

# 1. Write & Read JSON
json_path = RAW_DIR / "sample_products.json"
with json_path.open("w", encoding="utf-8") as f:
    json.dump(sample_products, f, indent=2)

with json_path.open("r", encoding="utf-8") as f:
    loaded_json = json.load(f)
print(f"Loaded {len(loaded_json)} records from JSON. First item: {loaded_json[0]['name']}")

# 2. Write & Read CSV
csv_path = RAW_DIR / "sample_products.csv"
fieldnames = ["product_id", "name", "category", "price"]

with csv_path.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(sample_products)

with csv_path.open("r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    loaded_csv = list(reader)
print(f"Loaded {len(loaded_csv)} records from CSV. First price type: {type(loaded_csv[0]['price'])}")