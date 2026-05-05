import streamlit as st
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))
from data_loader import load_data

st.set_page_config(page_title="Analytics Dashboard", layout="wide")

st.title("📊 Business Analytics Dashboard")

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
cities = st.sidebar.multiselect(
    "Select City",
    options=df["city"].unique(),
    default=df["city"].unique()
)

filtered_df = df[df["city"].isin(cities)]

# KPIs
total_revenue = filtered_df["revenue"].sum()
total_orders = filtered_df["orders"].sum()

col1, col2 = st.columns(2)
col1.metric("Total Revenue", f"₹ {total_revenue}")
col2.metric("Total Orders", total_orders)

# Charts
st.subheader("Revenue by City")
st.bar_chart(filtered_df.groupby("city")["revenue"].sum())

st.subheader("Revenue Trend")
st.line_chart(filtered_df.groupby("date")["revenue"].sum())
