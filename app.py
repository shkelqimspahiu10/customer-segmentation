import streamlit as st
import pandas as pd
import plotly.express as px
from rfm import compute_rfm

st.set_page_config(page_title="Customer Segmentation", layout="wide")
st.title("Customer Segmentation — RFM Analysis")

@st.cache_data
def load_rfm():
    return compute_rfm("orders.csv")

rfm = load_rfm()

# --- Segment Overview ---
st.subheader("Customer Segments")
seg_counts = rfm["segment"].value_counts().reset_index()
seg_counts.columns = ["segment", "count"]
fig1 = px.bar(seg_counts, x="segment", y="count",
              title="Customers by Segment",
              color="segment")
st.plotly_chart(fig1, use_container_width=True)

# --- Revenue by Segment ---
st.subheader("Revenue by Segment")
seg_revenue = rfm.groupby("segment")["monetary"].sum().reset_index()
seg_revenue.columns = ["segment", "revenue"]
fig2 = px.pie(seg_revenue, names="segment", values="revenue",
              title="Revenue Share by Segment")
st.plotly_chart(fig2, use_container_width=True)

# --- RFM Scatter ---
st.subheader("Recency vs Monetary Value")
fig3 = px.scatter(rfm, x="recency", y="monetary",
                  color="segment", size="frequency",
                  hover_data=["customer_id", "rfm_score"],
                  title="Recency vs Monetary Value by Segment")
st.plotly_chart(fig3, use_container_width=True)

# --- Segment Table ---
st.subheader("Segment Summary")
summary = rfm.groupby("segment").agg(
    customers=("customer_id", "count"),
    avg_recency=("recency", "mean"),
    avg_frequency=("frequency", "mean"),
    avg_monetary=("monetary", "mean"),
    total_revenue=("monetary", "sum")
).round(2).reset_index()
st.dataframe(summary, use_container_width=True)

# --- Full Table ---
st.subheader("Full Customer RFM Table")
st.dataframe(rfm, use_container_width=True)