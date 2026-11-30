import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Retail Analytics Dashboard",
    page_icon="🛍️",
    layout="wide"
)

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("Retail_Cleaned_Data.csv")
    df["Date"] = pd.to_datetime(df["Date"])

    forecast = pd.read_csv("Retail_Forecast.csv")
    forecast["Date"] = pd.to_datetime(forecast["Date"])

    stores = pd.read_csv("Store_Segmentation.csv")
    comparison = pd.read_csv("Model_Comparison.csv")

    return df, forecast, stores, comparison

df, forecast, stores, comparison = load_data()

# Dashboard Title
st.title("🛍️ Retail Analytics & AI Sales Forecasting")
st.caption("Sales performance | Business insights | Machine learning | Forecasting")

# Sidebar Filters
st.sidebar.header("Dashboard Filters")

categories = st.sidebar.multiselect(
    "Product Category",
    options=sorted(df["Product_Category"].unique()),
    default=sorted(df["Product_Category"].unique())
)

regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

locations = st.sidebar.multiselect(
    "Store Location",
    options=sorted(df["Store_Location"].unique()),
    default=sorted(df["Store_Location"].unique())
)

filtered_df = df[
    df["Product_Category"].isin(categories) &
    df["Region"].isin(regions) &
    df["Store_Location"].isin(locations)
]

# KPI Metrics
total_revenue = filtered_df["Revenue"].sum()
total_units = filtered_df["Units_Sold"].sum()
total_stores = filtered_df["Store_ID"].nunique()
total_products = filtered_df["Product_ID"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"₹{total_revenue/1e9:.2f} B")
c2.metric("Units Sold", f"{total_units:,}")
c3.metric("Stores", total_stores)
c4.metric("Products", total_products)

st.divider()

# Revenue by Category
category_sales = filtered_df.groupby("Product_Category")["Revenue"].sum().reset_index()

fig_category = px.bar(
    category_sales,
    x="Product_Category",
    y="Revenue",
    color="Product_Category",
    title="Revenue by Product Category"
)

st.plotly_chart(fig_category, use_container_width=True)

# Revenue by Region
region_sales = filtered_df.groupby("Region")["Revenue"].sum().reset_index()

fig_region = px.bar(
    region_sales,
    x="Region",
    y="Revenue",
    color="Region",
    title="Revenue by Region"
)

st.plotly_chart(fig_region, use_container_width=True)

# Monthly Revenue Trend
monthly = filtered_df.groupby(
    filtered_df["Date"].dt.to_period("M")
)["Revenue"].sum().reset_index()

monthly["Date"] = monthly["Date"].dt.to_timestamp()

fig_monthly = px.line(
    monthly,
    x="Date",
    y="Revenue",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig_monthly, use_container_width=True)

# Customer Analysis
customer_sales = filtered_df.groupby("Customer_Type")["Revenue"].sum().reset_index()

fig_customer = px.pie(
    customer_sales,
    names="Customer_Type",
    values="Revenue",
    title="Revenue by Customer Type"
)

st.plotly_chart(fig_customer, use_container_width=True)

# Payment Mode
payment_sales = filtered_df.groupby("Payment_Mode")["Revenue"].sum().reset_index()

fig_payment = px.bar(
    payment_sales,
    x="Payment_Mode",
    y="Revenue",
    color="Payment_Mode",
    title="Revenue by Payment Mode"
)

st.plotly_chart(fig_payment, use_container_width=True)

# Sales Forecast
st.header("📈 Sales Forecasting")

fig_forecast = px.line(
    forecast,
    x="Date",
    y="Predicted_Revenue",
    markers=True,
    title="Future Revenue Forecast (6 Months)"
)

st.plotly_chart(fig_forecast, use_container_width=True)

# Store Segmentation
st.header("🏬 Store Segmentation")

if "Cluster" in stores.columns:
    fig_clusters = px.scatter(
        stores,
        x="Total_Revenue",
        y="Total_Units_Sold",
        color="Cluster",
        title="Store Clusters"
    )

    st.plotly_chart(fig_clusters, use_container_width=True)

# Model Comparison
st.header("🤖 Forecast Model Comparison")

st.dataframe(comparison, use_container_width=True)

st.success("Dashboard loaded successfully!")