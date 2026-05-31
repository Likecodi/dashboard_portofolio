import pandas as pd 
import streamlit as st

from module.load_data import load_clean_data
from module.load_css import load_css
from module.model import MLModel

from chart.MLChart import MLChart

st.set_page_config(
    page_title="ML Analytics",
    layout='wide'
)

load_css()
st.markdown('<div class="main-title fade-in">ML Analytics</div>',
            unsafe_allow_html=True
            )
st.divider()

num_features = ['qty', 'discount_pct', 'margin_pct', 'product_rating', 'review_count', 'shipping_fee']
ohe_features = ['brand', 'category', 'channel', 'region', 'gender', 'device', 'promo_type']
ordinal_features = ['age_group']
cluster_feature = ['revenue', 'margin_pct', 'qty', 'discount_pct', 'product_rating', 'review_count']
df = load_clean_data()

#Section 1 
rf_result = MLModel(df).create_random_forest(num_features, ohe_features, ordinal_features)
chart = MLChart(df)

st.markdown("""<div class= "section-title">Predictive Model Return Risk Evaluation</div>""",
            unsafe_allow_html=True)

col1, col2 = st.columns([1.5,1])
with col1 : 
    st.plotly_chart(
        chart.ROC_curve(rf_result['Y_test'], rf_result['Y_prob'], rf_result['auc']),
        use_container_width=True
    )

with col2 : 
    st.plotly_chart(
        chart.feature_importance(rf_result['X_train_columns'],rf_result['model']),
        use_container_width=True
    )

st.markdown("""The Random Forest Classifier establishes a baseline AUC of 0.630 after 
            transitioning age_group to an Ordinal Encoder and scaling hyperparameters to 
            300 estimators with a max depth of 11. Although Ordinal Encoding mathematically 
            preserved the demographic sequence, the slight performance drop from 0.638 to 0.630 
            indicates that the tree architecture lost binary split entropy previously provided by 
            One-Hot expansion. Furthermore, the model flags margin_pct as a false proxy predictor, 
            as economic logic dictates that consumer return habits are driven by product defects or 
            bad reviews rather than internal business margins. To resolve this without blocking the 
            deployment lifecycle, the upcoming sprint will implement an asynchronous GridSearchCV pipeline 
            offline to isolate true behavioral features (review_count and product_rating) and eliminate 
            non-causal data leakage.""")
st.divider()

#Section 2 : 
clustering_results = MLModel(df).KMeans(cluster_feature)
chart = MLChart(clustering_results['df'])

st.markdown("""<div class = "section-title">Customer Behavioral Segmentation</div>""",
            unsafe_allow_html=True)
col1, col2 =st.columns([1.5, 1])
with col1 : 
    st.plotly_chart(
        chart.scatter_revenue_margin(clustering_results['df']),
        use_container_width=True
    )

with col2 : 
    st.plotly_chart(
        chart.segment_distribution(clustering_results['df']),
        use_container_width=True
    )

st.plotly_chart(
    chart.radar_segment_profile(clustering_results['profil'], clustering_results['cluster_name']),
    use_container_width=True
)

st.markdown("""The K-Means clustering pipeline successfully leverages dynamic Silhouette scoring 
            to mathematically optimize customer partitioning into three distinct, action-ready segments. 
            The High Value cluster isolates the core revenue engine (30% volume), commanding peak profit 
            margins and maximum product rating satisfaction without promotional incentives. Conversely, 
            the Shopper Budget segment captures the highest transaction velocity (56% volume) with balanced 
            metric baselines, while the Mid Tier cluster separates a highly price-sensitive cohort driven 
            exclusively by extreme discount acquisition at the cost of low margin contribution. This clear, 
            multidimensional profiling proves the framework's capability to untangle high-volume transactional 
            databases into distinct behavioral segments for precise target marketing deployment.""")


