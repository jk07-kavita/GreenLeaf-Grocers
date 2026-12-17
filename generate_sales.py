import pandas as pd
import random
from datetime import date, timedelta

products = pd.read_csv("data/products.csv")
sales = pd.read_csv("data/sales.csv")

names = ["Rohan Sharma", "Priya Verma", "Amit Patel]", "Neha Singh", "Rohit Kumar", "Pooja Jain", "Ankit Gupta", "Simran Kaur", "vikas Yadav", "Meera Joshi"]

new_sales = []

for i in range(490):
    product = products.sample(1).iloc[0]
    quantity = random.randint(1,3)
    price = float(product["price"])

    new_sales.append({
        "id":len(sales) + i + 1,
        "customer_name":random.choice(names),"product_name":product["product_name"],"quantity": quantity,"price": price,"total": quantity * price,"date": (date(2026,1,1) + timedelta(days=random.randint(0,350))).isoformat(),"bill_id": f"DEMO{len(sales) + i + 1:04d}"})
demo = pd.DataFrame(new_sales)
demo.to_csv("data/demo_sales.csv",index=False)

print("Demo transcations created:",len(demo))
print("saved in data/demo_sales.csv")

