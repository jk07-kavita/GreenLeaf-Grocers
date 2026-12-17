import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO
st.set_page_config(page_title="GreenLeaf Grocers",page_icon=" ",layout="wide")

st.title(" GreenLeaf Grocers")
st.subheader("Sales and Inventory Management Dashboard")

st.success("Welcome to GreenLeaf Grocers Dashboard!")

#Load Project Data

products = pd.read_csv("data/products.csv")
real_sales = pd.read_csv("data/sales.csv")
demo_sales = pd.read_csv("data/demo_sales.csv")
sales = pd.concat([real_sales,demo_sales], ignore_index=True)
st.success(f"Total sales records:{len(sales)}")

sales["product_name"] = sales["product_name"].astype(str)
sales["customer_name"] = sales["customer_name"].astype(str)

sales["quantity"] = pd.to_numeric(sales["quantity"],errors="coerce").fillna(0)
sales["price"] = pd.to_numeric(sales["price"],errors="coerce").fillna(0)
sales["total"] = pd.to_numeric(sales["total"],errors="coerce").fillna(0)

#Business Performance

st.header("Business Performance")
total_revenue = sales["total"].sum()
total_bills = sales["bill_id"].nunique()
total_products = len(products)

low_stock = len(products[products["quantity"] < 20])
average_bill = (total_revenue / total_bills if total_bills > 0 else 0)

#Display KPI Cards

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"INR{total_revenue:,.2f}")
col2.metric("Total Bills", total_bills)
col3.metric("Total Products", total_products)
col4.metric("Low Stock Items", low_stock)

st.subheader("Average Bill Value")
st.metric("Average Bill", f"INR{average_bill:,.2f}")

st.header("Product Inventory")

st.dataframe(products,use_container_width=True)

st.subheader("Search Products")

search_name = st.text_input("Enter product name")
if search_name:
    filtered_products = products[products["product_name"].str.contains(search_name,case=False,na=False)]
    st.dataframe(filtered_products,use_container_width=True)


st.header("Product-wise Revenue")
product_revenue = sales.groupby("product_name")["total"].sum()
fig,ax = plt.subplots()
product_revenue.plot(kind="bar",ax=ax)

ax.set_xlabel("product")
ax.set_ylabel("Revenue (INR)")
ax.set_title("Revenue by product")

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)


st.subheader("Daily Sales Trend")
sales["date"] = pd.to_datetime(sales["date"],errors="coerce",dayfirst=True)
sales["total"] = pd.to_numeric(sales["total"],errors="coerce").fillna(0)

daily_sales = (sales.dropna(subset=["date"]).groupby(sales["date"].dt.date)["total"].sum().reset_index())

daily_sales.columns = ["Date", "Revenue"] 
if not daily_sales.empty:
    daily_sales = daily_sales.sort_values("Date")
    st.line_chart(daily_sales,x="Date",y="Revenue")
else:
    st.warning("No valid sales dates available.")

st.header("Low Stock Alert")
low_stock_products = products[products["quantity"] < 20]
if not low_stock_products.empty:
    st.warning("some products have low stock!")
    st.dataframe(low_stock_products,use_container_width=True)
else:
    st.success("All products have sufficient stock!")


st.header("Category-wise revenue")

category_sales = sales.merge(products[["product_name","category"]],on="product_name",how="left")
category_revenue = category_sales.groupby("category")["total"].sum()
fig, ax = plt.subplots()
category_revenue.plot(kind="pie",autopct="%1.1f%%",ax=ax)
ax.set_ylabel("")
ax.set_title("Revenue share by category")
st.pyplot(fig)


st.header("Sales Transcations")
st.dataframe(sales.sort_values(by="date",ascending=False),use_container_width=True) 

st.header("Daily sales report")

daily_report = sales.groupby("date").agg(Total_Revenue=("total", "sum"),Total_Bills=("bill_id", "nunique"),
Total_Quantity=("quantity", "sum")).reset_index()

st.dataframe(daily_report,use_container_width=True) 

st.header("Monthly sales report")
sales["month"] = sales["date"].dt.to_period("M").astype(str)

monthly_report = sales.groupby("month").agg(Total_Revenue=("total", "sum"),Total_Bills=("bill_id", "nunique"),Total_Quantity=("quantity", "sum")).reset_index()
st.dataframe(monthly_report,use_container_width=True)

st.header("Top-selling Products")

top_products = sales.groupby("product_name").agg(Total_Quantity_sold=("quantity", "sum"),Total_Revenue=("total", "sum")).reset_index()

top_products = top_products.sort_values(by="Total_Quantity_sold", ascending=False)

st.dataframe(top_products,use_container_width=True)


st.header("Low stock report")

low_stock_report = products[products["quantity"] < 20].copy()

low_stock_report["Stock_Status"] = "Reorder Required"

st.dataframe(low_stock_report,use_container_width=True)


st.header("Product expiry report")

products["expiry_date"] = pd.to_datetime(products["expiry_date"],errors="coerce")

today = pd.Timestamp.today().normalize()
expiry_limit = today + pd.Timedelta(days=15)

expiry_report = products[(products["expiry_date"] >= today) & (products["expiry_date"] <= expiry_limit)]

st.dataframe(expiry_report,use_container_width=True)


st.header("Download business reports")

#Download daily sales report
daily_csv = daily_report.to_csv(index=False).encode("utf-8")

st.download_button(
label="Download daily sales report",data=daily_csv,file_name="daily_sales_report.csv",mime="text/csv")

#Download monthly sales report
monthly_csv = monthly_report.to_csv(index=False).encode("utf-8")

st.download_button(label="Download monthly sales report",data=monthly_csv,file_name="monthly_sales_report.csv",mime="text/csv")

#Download top-selling products
top_csv = top_products.to_csv(index=False).encode("utf=8")

st.download_button(label="Download top products report",data=top_csv,file_name="top_products_report.csv",mime="text/csv")


low_stock_csv = low_stock_report.to_csv(index=False).encode("utf-8")

st.download_button(label="Download low stock report", data=low_stock_csv,file_name="low_stock_report.csv", mime="text/csv")

st.header("Customer PDF bill")

bill_options = sales["bill_id"].dropna().unique()
selected_bill = st.selectbox("select bill ID",bill_options)

if st.button("Generate PDF bill"):
    bill_data = sales[sales["bill_id"] == selected_bill
    ]
    buffer = BytesIO()

    pdf = canvas.Canvas(buffer,pagesize=A4)

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(180,800, "GreenLeaf Grocers")
    pdf.setFont("Helvetica", 12)
    pdf.drawString(50,760, f"Bill ID:{selected_bill}")
    pdf.drawString(50,740, f"Customer:{bill_data.iloc[0]['customer_name']}")
    y = 700

    pdf.drawString(50,y, "product")
    pdf.drawString(280,y, "Quantity")
    pdf.drawString(380,y, "price")
    pdf.drawString(470,y, "Total")

    y-=25

    for _, item in bill_data.iterrows():

        pdf.drawString(50,y,str(item["product_name"]))
        pdf.drawString(280,y,str(item["quantity"]))
        pdf.drawString(380,y,str(item["price"]))
        pdf.drawString(470,y,str(item["total"]))

        y-=25

    grand_total = bill_data["total"].sum()
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(50,y -20,f"Grand total: INR {grand_total:.2f}")
    pdf.save()

    buffer.seek(0)
    st.download_button(label="Download PDF bill",data=buffer,file_name=f"bill_{selected_bill}.pdf",mime="application/pdf")