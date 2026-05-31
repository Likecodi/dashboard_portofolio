import pandas as pd 
import streamlit as st

from module.load_css import load_css

st.set_page_config(
    page_title="Retail Executive Intellegence System",
    page_icon="📊",
    layout='wide'
)
load_css()

st.markdown('<div class="main-title fade-in">Retail Executive Intellegence System</div>',
            unsafe_allow_html=True
            )
st.divider()

st.markdown("""
            ### 🚀 Transforming Raw Commerce Telemetry into Production-Ready Insights
            An end-to-end analytics platform that transforms raw commerce data into reliable business 
            insights through data quality auditing, business intelligence, and machine learning workflows.""")

col1, col2, col3 = st.columns(3)
with col1 : 
    st.markdown("""<div class = "card">
                    <div class = "homecard-title">Data Quality</div>
                    <div class = "homecard-text">Validate data integrity and identify issues before downstream analysis.</div>
                </div>""",
                unsafe_allow_html=True)

with col2 : 
    st.markdown("""<div class = "card">
                    <div class = "homecard-title">Business Intelligence</div>
                    <div class = "homecard-text">Analyze business performance through descriptive and exploratory analytics.</div>
                </div>""",
                unsafe_allow_html=True)
    
with col3 : 
    st.markdown("""<div class = "card">
                    <div class = "homecard-title">Machine Learning</div>
                    <div class = "homecard-text">VReveal behavioral patterns and predictive relationships within the dataset.</div>
                </div>""",
                unsafe_allow_html=True)

st.divider()
st.warning("📌 **Note:** This dataset was generated for educational and portfolio purposes and does not represent any real company or customer information.")
st.info("💡 **Navigation Guide:** Use the sidebar menu to explore **Data Quality Check** pipelines, drill down into **Analytical Dashboards**, or review behavioral telemetry under **ML Analytics**.")

st.markdown("""
### 🛠️ System Architecture Overview
This project follows a modular architecture designed to separate data processing, analytics, and visualization responsibilities into independent components.

1. **Data Processing Layer (`cleaner.py` & `feature.py`):** Handles data cleaning, missing-value treatment, categorical standardization, and feature engineering through a chained processing pipeline.
2. **Analytics Layer (`model.py`):** Provides machine learning capabilities including customer segmentation using K-Means clustering and operational risk prediction using Random Forest classification.
3. **Visualization Layer (`custom.css`):** Maintains a consistent visual experience through centralized Plotly styling and custom Streamlit components.
""")