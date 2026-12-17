import pandas as pd


products = pd.read_csv("data/products.csv")
sales = pd.read_csv("data/sales.csv")

print("products loaded successfully!")
print("sales data loaded successfully!")
print(sales)
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st



def main():
    print("GreenLeaf Grocers")
    print ("Inventory Management system")

    print("Application started successfully!")
    print("1.Login")
    print("2.Product Management")
    print("3.Billing")
    print("4.Dashboard")
    print("5.Reports")



main()
import pandas as pd

products = pd.read_csv("data/products.csv")

print("\nProduct Inventory")
print(products)
print("\nInventory Summary")

total_products = len(products)

total_stock=products["quantity"].sum()

total_value = (
    products["price"]*
products["quantity"]
).sum()

print("total products:",total_products)
print("total stock:",total_stock)
print("total inventory value: Rs.",total_value)

print("\nproduct search")
search_name = input("enter product name:")
result = products[

products["product_name"].str.contains(
        search_name, case=False, na=False
    )
]
if len(result) > 0:
    print("\nproduct found:")
    print(result)
else:
    print("product not found!")

print("\nLow Stock Report")

low_stock = products[products["quantity"]<20]

if len(low_stock) > 0:
    print("Low Stock Products:")
    print(low_stock)
else:
    print("All products have sufficient stock.") 

print("\nAdd New Product")

new_id = int(input("Enter product ID: "))
if products.empty:
    new_id = 101
else:
    new_id = max(101, int(products["product_id"].max()) + 1)

print("Generated product ID:", new_id)
new_name = input("Enter product name: ")
new_category = input("Enter category: ")
new_price = float(input("Enter price: "))
new_quantity = int(input("Enter quantity: "))
new_expiry = input("Enter expiry date(YYYY-MM-DD: ")
new_product = pd.DataFrame([{
    "product_id":new_id,
    "product_name":new_name,
    "category":new_category,
    "price":new_price,
    "quantity":new_quantity,
    "expiry_date":new_expiry 
}])

products = pd.concat([products,new_product],ignore_index=True)

products.to_csv("data/products.csv",index=False)

print("\nProduct added successfully!")
print(products)

print("\nUpdate Product")

update_id = int(input("Enter product ID to update: "))

if update_id in products["product_id"].values:
    
    new_price = float(input("Enter new price: "))
    new_quantity = int(input("Enter new quntity: "))

    products.loc[
        products["product_id"] == update_id, "price" ] = new_price
    
    products.loc[
        products["product_id"] == update_id, "quantity" ] = new_quantity   
  
    products.to_csv("data/products.csv",index=False)
  
    print("product updated successfully!")

else:
    print("product ID not found!")

print("\nDelete Product")

delete_id = int(input("Enter product ID to delete: "))

if delete_id in products["product_id"].values:

    products = products[products["product_id"] != delete_id]

    products.to_csv("data/products.csv",index=False)

    print("product deleted successfully!")

else:
    print("product ID not found!")

print("\nCustomer Billing")
bill_id = int(input("Enter bill ID: "))
customer_name = input("Enter customer name: ")
product_id = int(input("Enter product ID: "))
quantity = int(input("Enter quntity: "))

if product_id in products["product_id"].values:

    product = products[products["product_id"] == product_id].iloc[0]

    price = product["price"]
    total = price * quantity

if quantity <= 0:
    print("Quantity must be greater than zero!")
elif quantity > product["quantity"]:
    print("Insufficient stock!")

    print("\nGreenLeaf Grocers")
    print("Bill ID:", bill_id)
    print("customer:", customer_name)
    print("product:", product["product_name"])
    print("Quantity:", quantity)
    print("price:", price)
    print("Total amount: Rs.", total)
    
else:
    print("product not found")

new_sale = pd.DataFrame([{
    "bill_id": bill_id,
    "customer_name": customer_name,
    "product_name": product["product_name"],
    "quantity": quantity,
    "price": price,
    "total":total,
    "date":
pd.Timestamp.today().strftime("%d-%m-%y")
}])

sales = pd.concat([sales,new_sale],ignore_index=True)

sales.to_csv("data/sales.csv",index=False)

print("Bill saved successfully!")

print("\nSales Summary")

total_revenue = sales["total"].sum()

total_bills = sales["bill_id"].nunique()

total_items_sold = sales["quantity"].sum()

print("Total revenue: Rs.", total_revenue)
print("Total bills:", total_bills)
print("Total items sold:", total_items_sold)

print("\nTop selling products")

top_products = sales.groupby("product_name")["quantity"].sum()

top_products = top_products.sort_values(ascending=False)

print(top_products)

print("\nDaily sales report")

sales["date"] = pd.to_datetime(
    sales["date"],format="mixed",dayfirst=True
)
daily_sales = sales.groupby(sales["date"].dt.date)["total"].sum()

print(daily_sales)

print("\nMonthly sales report")

sales["month"] = sales["date"].dt.to_period("M")
monthly_sales = sales.groupby("month")["total"].sum()

print(monthly_sales)


print("\nBusiness Performance Analysis")
if not sales.empty:
    
    total_revenue = sales["total"].sum()
    total_bills = sales["bill_id"].nunique()
    average_bill_value = total_revenue / total_bills
    total_quntity = sales["quantity"].sum()
    
    print("Total revenue: Rs.", total_revenue)
    print("Total Bills:", total_bills)
    print("Average Bill value: Rs.", round(average_bill_value, 2))
    print("Total Quantity Sold:", total_quntity)
else:
    print("No sales data available!")


print("\nProduct wise Revenue Analysis")

product_revenue = sales.groupby("product_name")["total"].sum()
product_revenue = product_revenue.sort_values(ascending=False)

print(product_revenue)


print("\nCategory Wise Revenue Analysis")

sales_category = sales.merge(products[["product_name", "category"]],on="product_name",how="left")
category_revenue = sales_category.groupby("category")["total"].sum()

category_revenue = category_revenue.sort_values(ascending=False)

print(category_revenue)



print("\nBest Selling Product")

best_product = sales.groupby("product_name")["quantity"].sum().idxmax()
best_quantity = sales.groupby("product_name")["quantity"].sum().max()

print("Best Selling Product:", best_product)
print("Total Quantity Sold:", best_quantity)


print ("\nLow Stock Analysis")
low_stock = products[products["quantity"] < 20]

print(low_stock[["product_id","product_name","quantity"]])

print("\nTotal Low Stock Products:",len(low_stock))


print("\nRevenue VS Quantity Analysis")

product_analysis = sales.groupby("product_name").agg({"total": "sum", "quantity": "sum"})
product_analysis = product_analysis.sort_values(by="total",ascending=False)

print(product_analysis)


print("\nProduct Revenue Chart")

product_revenue = sales.groupby("product_name")["total"].sum()
product_revenue.plot(kind="bar",title="product-wise Revenue")

plt.xlabel("product name")
plt.ylabel("revenue(Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


print("\nDaily Revenue Trend Chart")

daily_revenue = sales.groupby("date")["total"].sum()
print("\nDaily Revenue Data:")
print(daily_revenue)

print("Number of sales dates:",len(daily_revenue))
daily_revenue.plot(kind="line",marker="o",title="Daily Revenue Trend")

plt.xlabel("Date")
plt.ylabel("Revenue(Rs.)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()