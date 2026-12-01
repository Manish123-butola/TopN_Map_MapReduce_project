import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Top-N MapReduce Dashboard",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "sales.csv"

st.title("📊 Top-N Best Selling Products")
st.subheader("Pipelined MapReduce Jobs Analytics Dashboard")

df = pd.read_csv(DATA_PATH)
df["Revenue"] = df["Quantity"] * df["Price"]

total_transactions = len(df)
total_products = df["Product"].nunique()
total_quantity = df["Quantity"].sum()
total_revenue = df["Revenue"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", f"{total_transactions:,}")
col2.metric("Total Products", total_products)
col3.metric("Units Sold", f"{total_quantity:,}")
col4.metric("Total Revenue", f"₹{total_revenue:,.0f}")

st.divider()

quantity_sales = (
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

revenue_sales = (
    df.groupby("Product")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

left, right = st.columns(2)

with left:
    st.subheader("🏆 Top 5 Best Selling Products")
    top5 = quantity_sales.head(5)
    st.bar_chart(top5)

with right:
    st.subheader("💰 Revenue by Product")
    st.bar_chart(revenue_sales)

st.divider()

st.subheader("📋 Product Sales Details")

summary = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
).reset_index()

summary = summary.sort_values(
    by="Total_Quantity", ascending=False
)

st.dataframe(summary, use_container_width=True)

st.success("Dashboard loaded successfully!")