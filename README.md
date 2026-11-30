# 🛍️ Retail Analytics & AI-Powered Sales Forecasting

## 📌 Project Overview

This project focuses on retail sales analysis, business insights, store segmentation, and future revenue forecasting using data analytics and machine learning. It transforms retail sales data into meaningful insights to support data-driven business decisions.

The project includes data cleaning, exploratory data analysis (EDA), sales forecasting using SARIMA, store segmentation using K-Means clustering, and an interactive dashboard built using Streamlit.

## 🎯 Objectives

- Analyze retail sales performance and revenue trends.
- Identify top-performing product categories, regions, and stores.
- Understand customer purchasing behavior.
- Forecast future monthly revenue using time-series forecasting.
- Segment stores using K-Means clustering.
- Develop an interactive dashboard for visualizing business insights.

## 🛠️ Technologies Used

- **Python**
- **Pandas & NumPy** – Data cleaning and analysis
- **Matplotlib & Seaborn** – Data visualization
- **Scikit-learn** – Machine learning and clustering
- **Statsmodels** – SARIMA forecasting
- **Plotly** – Interactive visualizations
- **Streamlit** – Interactive dashboard
- **Google Colab** – Data analysis and model development
- **Visual Studio Code** – Dashboard development

## 📊 Project Workflow

1. Data Collection
2. Data Cleaning & Preprocessing
3. Exploratory Data Analysis (EDA)
4. Business Insights & Visualization
5. Monthly Sales Aggregation
6. Sales Forecasting using SARIMA
7. Model Evaluation
8. Store Segmentation using K-Means
9. Interactive Dashboard Development

## 📈 Sales Forecasting

Monthly revenue was aggregated to build a time-series forecasting model.

Two forecasting approaches were evaluated:

- Seasonal Naive Forecasting
- SARIMA (Seasonal Autoregressive Integrated Moving Average)

### Model Evaluation

| Model | MAE | RMSE | MAPE |
|---|---|---|---|
| Seasonal Naive | 66.81M | 83.81M | 5.29% |
| SARIMA | 40.16M | 44.27M | 3.17% |

SARIMA achieved lower MAE, RMSE, and MAPE than the Seasonal Naive model on the selected test period.

## 🔮 Future Revenue Forecast

The SARIMA model was used to forecast monthly revenue for the next six months (January–June 2025).

## 🏬 Store Segmentation

K-Means clustering was applied to store-level data using:

- Total Revenue
- Total Units Sold
- Average Store Rating
- Average Stock on Hand

Stores were grouped into three clusters to explore similarities in store performance and operational characteristics.

## 💡 Key Business Insights

- Home Appliances generated the highest revenue among product categories.
- South was the highest-revenue region.
- Chennai was the highest-revenue store location.
- Debit Card was the most frequently used payment mode.
- Returning customers contributed the highest revenue.

## 📊 Interactive Dashboard

The Streamlit dashboard provides:

- Revenue and sales KPIs
- Revenue by product category
- Revenue by region
- Monthly revenue trends
- Customer-type analysis
- Payment-mode analysis
- Future sales forecasting
- Store segmentation visualization
- Forecast model comparison


```

## 📂 Project Files

- `app.py` – Streamlit dashboard application
- `Retail_Cleaned_Data.csv` – Cleaned retail dataset
- `Retail_Forecast.csv` – Future revenue forecast
- `Store_Segmentation.csv` – Store-level segmentation results
- `Cluster_Summary.csv` – Cluster summary statistics
- `Model_Comparison.csv` – Forecast model evaluation results
- `Retail_Analytics.ipynb` – Data analysis and model development notebook
- `requirements.txt` – Project dependencies

## ⚠️ Limitations

- The forecasting model uses 24 months of aggregated monthly sales data.
- Forecasting performance is evaluated using a six-month test period.
- Store segmentation is exploratory due to the limited number of stores.


