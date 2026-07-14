import pandas as pd
from faker import Faker
import random
import os

fake = Faker("en_IN")

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

customers = []

customer_types = ["Regular", "Premium", "Gold"]
genders = ["Male", "Female"]

for customer_id in range(1, 1001):

    customers.append({
        "customer_id": customer_id,
        "customer_name": fake.name(),
        "email": fake.email(),
        "phone": fake.msisdn()[:10],
        "city": fake.city(),
        "state": fake.state(),
        "gender": random.choice(genders),
        "customer_type": random.choice(customer_types),
        "registration_date": fake.date_between(
            start_date="-3y",
            end_date="today"
        )
    })

customers_df = pd.DataFrame(customers)

customers_df.to_csv(
    "data/customers.csv",
    index=False
)

print("customers.csv generated successfully")
# -----------------------------
# Generate Products
# -----------------------------

products = []

categories = {
    "Electronics": [
        "Laptop", "Mouse", "Keyboard", "Monitor", "Printer",
        "Tablet", "Speaker", "Headphones", "SSD", "Router",
        "Webcam", "Projector", "Power Bank", "Smart Watch", "Mobile Phone"
    ],
    "Furniture": [
        "Office Chair", "Study Table", "Sofa", "Dining Table",
        "Bookshelf", "Wardrobe", "TV Unit", "Bed", "Coffee Table", "Stool"
    ],
    "Fashion": [
        "Shirt", "T-Shirt", "Jeans", "Jacket", "Shoes",
        "Sneakers", "Kurta", "Saree", "Handbag", "Wallet"
    ],
    "Home": [
        "Mixer", "Cooker", "Fan", "Iron Box", "Vacuum Cleaner",
        "Water Bottle", "Storage Box", "Curtains", "Clock", "Lamp"
    ],
    "Sports": [
        "Cricket Bat", "Football", "Basketball", "Tennis Racket",
        "Gym Gloves", "Yoga Mat", "Dumbbell", "Helmet", "Skipping Rope", "Badminton Set"
    ],
    "Grocery": [
        "Rice", "Wheat Flour", "Sugar", "Cooking Oil",
        "Tea Powder", "Coffee", "Salt", "Biscuits",
        "Milk Powder", "Corn Flakes"
    ]
}

brands = [
    "Dell", "HP", "Lenovo", "Samsung", "LG",
    "Nike", "Adidas", "Puma", "Boat", "Sony",
    "Prestige", "Philips", "Godrej", "Tata", "Amul"
]

product_id = 1

for category, product_list in categories.items():

    for product in product_list:

        products.append({
            "product_id": product_id,
            "product_name": product,
            "category": category,
            "brand": random.choice(brands),
            "unit_price": random.randint(100, 50000),
            "stock_quantity": random.randint(20, 500)
        })

        product_id += 1

products_df = pd.DataFrame(products)

products_df.to_csv(
    "data/products.csv",
    index=False
)

print("products.csv generated successfully")
# -----------------------------
# Generate Sales
# -----------------------------

import numpy as np

sales = []

payment_modes = [
    "Cash",
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking"
]

invoice_number = 100001

for i in range(10000):

    customer = random.randint(1, len(customers_df))
    product = random.randint(1, len(products_df))

    quantity = random.randint(1, 10)

    unit_price = products_df.loc[
        products_df["product_id"] == product,
        "unit_price"
    ].values[0]

    discount = random.randint(0, 500)

    tax = round(unit_price * quantity * 0.18, 2)

    total = (unit_price * quantity) - discount + tax

    sales.append({

        "invoice_no": f"INV{invoice_number}",

        "customer_id": customer,

        "product_id": product,

        "quantity": quantity,

        "unit_price": unit_price,

        "discount": discount,

        "tax": tax,

        "total_amount": total,

        "payment_mode": random.choice(payment_modes),

        "sale_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        )

    })

    invoice_number += 1

sales_df = pd.DataFrame(sales)

sales_df.to_csv(
    "data/sales.csv",
    index=False
)

print("sales.csv generated successfully")
# -------------------------------------
# Inject bad data for testing
# -------------------------------------

# Duplicate Invoice
#sales_df.loc[10, "invoice_no"] = sales_df.loc[9, "invoice_no"]

# Negative Quantity
#sales_df.loc[20, "quantity"] = -5

# Negative Price
#sales_df.loc[30, "unit_price"] = -1000

# Invalid Payment Mode
#sales_df.loc[40, "payment_mode"] = "Bitcoin"

# Future Date
#sales_df.loc[50, "sale_date"] = "2035-01-01"

# Invalid Customer
#sales_df.loc[60, "customer_id"] = 999999

# Invalid Product
#sales_df.loc[70, "product_id"] = 999999

# Null Customer
#sales_df.loc[80, "customer_id"] = None
sales_df.to_csv(
    "data/sales.csv",
    index=False
)

print("sales.csv generated successfully")