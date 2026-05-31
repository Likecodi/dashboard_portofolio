import pandas as pd 
import streamlit as st

from module.load_data import load_raw_data, load_clean_data
from module.load_css import load_css

from chart.data_quality import DataQualityCheck

st.set_page_config(
    page_title="Data Quality Check",
    layout='wide'
)

load_css()

st.markdown('<div class="main-title fade-in">Data Quality Check</div>', unsafe_allow_html=True)
st.divider()

df_raw = load_raw_data()
df_clean = load_clean_data()

# data comparison
def count_outliers_iqr(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = df[(df[column] < lower) | (df[column] > upper)]
    return outliers.shape[0]

before_rows = df_raw.shape[0]
after_rows = df_clean.shape[0]

before_missing = (df_raw.isnull().sum().sum()/df_raw.size)*100
after_missing = (df_clean.isnull().sum().sum()/df_clean.size)*100

before_duplicates = df_raw.duplicated().sum()
after_duplicates = df_clean.duplicated().sum()

before_outliers = count_outliers_iqr(df_raw, 'revenue')
after_outliers = count_outliers_iqr(df_clean,'revenue')

# Short Explanation About The Data
st.markdown("""<div class = "section-title">Revenue Data Quality Overview</div>""",
            unsafe_allow_html = True)
st.markdown("""This page presents a comparative overview of transaction-level revenue data before and after preprocessing. 
            The analysis focuses on identifying common data quality issues - including duplicate records, missing values, 
            inconsistent entries, and extreme outliers - that may reduce analytical reliability.
            By applying a structured cleaning pipeline, the dataset becomes more stable,
             interpretable, and suitable for downstream business analysis and visualization while preserving the overall transaction behavior""")
st.divider()



# Impact Summary 
st.subheader("Data Quality Impact Summary")

st.markdown("""
The dataset was evaluated and cleaned to improve reliability,
consistency, and analytical readiness before further analysis.
""")

# =========================================
# IMPACT CARDS
# =========================================
col1, col2, col3, col4 = st.columns(4)

# -------- CARD 1 --------
with col1:
    delta_rows = after_rows - before_rows
    st.markdown(f"""
    <div class="impact-card">
        <div class="metric-title">Rows</div>
        <span class="before-value">{before_rows:,}</span>
        <span class="arrow">→</span>
        <span class="after-value">{after_rows:,}</span>
        <div class="{ 'delta-good' if delta_rows >= 0 else 'delta-bad' }">
            {delta_rows:+,} rows
        </div>
    </div>
    """, unsafe_allow_html=True)

# -------- CARD 2 --------
with col2:
    delta_missing = before_missing - after_missing
    st.markdown(f"""
    <div class="impact-card">
        <div class="metric-title">Missing Values</div>
        <span class="before-value">{before_missing:.1f}%</span>
        <span class="arrow">→</span>
        <span class="after-value">{after_missing:.1f}%</span>
        <div class="delta-good">
            -{delta_missing:.1f}%
        </div>
    </div>
    """, unsafe_allow_html=True)

# -------- CARD 3 --------
with col3:
    delta_duplicates = before_duplicates - after_duplicates
    st.markdown(f"""
    <div class="impact-card">
        <div class="metric-title">Duplicate Rows</div>
        <span class="before-value">{before_duplicates:,}</span>
        <span class="arrow">→</span>
        <span class="after-value">{after_duplicates:,}</span>
        <div class="delta-good">
            -{delta_duplicates:,} duplicates
        </div>
    </div>
    """, unsafe_allow_html=True)

# -------- CARD 4 --------
with col4:
    delta_outliers = before_outliers - after_outliers
    st.markdown(f"""
    <div class="impact-card">
        <div class="metric-title">Outliers</div>
        <span class="before-value">{before_outliers:,}</span>
        <span class="arrow">→</span>
        <span class="after-value">{after_outliers:,}</span>
        <div class="delta-good">
            -{delta_outliers:,} outliers
        </div>
    </div>
    """, unsafe_allow_html=True)
st.divider()

#Before Cleaning Chart
st.markdown("""<div class = "section-title">Revenue Distribution Before Data Cleaning</div>""", unsafe_allow_html=True)

col1, col2 = st.columns([2,1])
df_raw = DataQualityCheck(df_raw)
with col1 : 
    st.plotly_chart(
        df_raw.get_distribution(),
        use_container_width=True
    )
with col2 : 
    st.plotly_chart(
        df_raw.get_box(),
        use_container_width=True
    )
st.markdown("""The initial revenue distribution is heavily right-skewed, 
            indicating that most transactions occur at low revenue ranges 
            while a small number of extreme transactions dominate the upper tail""")
st.divider()

# Cleaning Procces
st.markdown("""<div class = "section-title">Cleaning Process</div>""", unsafe_allow_html=True)
st.markdown("""The preprocessing pipeline includes :<br><br>
            1. Duplicate transaction removal<br>
            2. Standardizing categorical labels<br>
            3. Missing value handling<br>
            4. Feature recalculation<br>
            5. Outlier treatment<br><br>
            This is done to improve data consistency and analytical reliability.""", unsafe_allow_html=True)

#After Cleaning Chart
st.markdown("""<div class = "section-title">Revenue Distribution After Data Cleaning</div>""", unsafe_allow_html=True)

col1, col2 = st.columns([2,1])
df_clean = DataQualityCheck(df_clean)
with col1 : 
    st.plotly_chart(
        df_clean.get_distribution(),
        use_container_width=True
    )
   
with col2 : 
    st.plotly_chart(
        df_clean.get_box(),
        use_container_width=True
    )
st.markdown("""After preprocessing, the revenue distribution becomes more stable and representative 
            while preserving the overall transaction pattern observed in the original dataset.
            The cleaned dataset exhibits a more controlled spread with reduced influence from 
            extreme observations, resulting in improved interpretability and statistical stability.""")
st.divider()

# Final Takeaway
st.markdown("""<div class = "section-title">Final Takeaway</div>""", unsafe_allow_html=True)
st.markdown("""Overall, the preprocessing process improves dataset reliability and creates a stronger
            foundation for downstream business analysis and visualization""")