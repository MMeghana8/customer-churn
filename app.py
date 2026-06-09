import streamlit as st
import pandas as pd
import plotly.express as px

# Page Settings
st.set_page_config(
    page_title="Customer Churn Dashboard",
    layout="wide"
)

# Load Dataset
df = pd.read_csv("data/customer_churn_sample.csv")

# Title
st.title("📊 Customer Churn Analysis Dashboard")

# Dataset Preview
st.subheader("Dataset Preview")
st.dataframe(df)

# KPIs
total_customers = len(df)
churned_customers = len(df[df["Churn"] == "Yes"])
churn_rate = round((churned_customers / total_customers) * 100, 2)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Customers", total_customers)

with col2:
    st.metric("Churned Customers", churned_customers)

with col3:
    st.metric("Churn Rate (%)", churn_rate)

st.divider()

# Contract Type vs Churn
st.subheader("Contract Type vs Churn")

fig1 = px.histogram(
    df,
    x="Contract",
    color="Churn",
    barmode="group"
)

st.plotly_chart(fig1, use_container_width=True)

# Monthly Charges vs Churn
st.subheader("Monthly Charges vs Churn")

fig2 = px.box(
    df,
    x="Churn",
    y="MonthlyCharges"
)

st.plotly_chart(fig2, use_container_width=True)

# Tenure Distribution
st.subheader("Tenure Distribution")

fig3 = px.histogram(
    df,
    x="tenure",
    color="Churn"
)

st.plotly_chart(fig3, use_container_width=True)

# Payment Method vs Churn
st.subheader("Payment Method vs Churn")

fig4 = px.histogram(
    df,
    x="PaymentMethod",
    color="Churn",
    barmode="group"
)

st.plotly_chart(fig4, use_container_width=True)

# Insights
st.subheader("Key Insights")

st.write(
    """
    • Month-to-month customers show higher churn.
    
    • Customers using Electronic Check churn more frequently.
    
    • Higher monthly charges are associated with churn.
    
    • Long-tenure customers tend to stay with the company.
    """
)