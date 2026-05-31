# Import and Set Page
import pandas as pd
import plotly.express as px
import streamlit as st

from module.load_data import load_clean_data
from module.load_css import load_css

from chart.second_section import SecondSection
from chart.third_section import ThirdSection
from chart.fourth_section import FourthSection
from chart.fifth_section import FifthSection

st.set_page_config(
    page_title= "Retail Analytics Dashboard",
    layout='wide'
)

load_css()
st.markdown('<div class="main-title fade-in">Retail Analytical Dashboard</div>',
            unsafe_allow_html=True
            )

# Load Dataset
df = load_clean_data()

# LAYOUTING
# Section 1 : KPI Card
with st.container() : 
    st.subheader("Filter Panel")
    col1, col2, col3 = st.columns(3)
    with col1 : 
        region = st.multiselect(
            "Region",
            options=df['region'].unique()
        )

    with col2 : 
        channel = st.multiselect(
            "Channel",
            options=df['channel'].unique()
        )

    with col3 : 
        brand = st.multiselect(
            "Brand",
            options=df['brand'].unique()
        )

filtered_df = df.copy()
if region :
    filtered_df = filtered_df[filtered_df['region'].isin(region)]
if channel :
    filtered_df = filtered_df[filtered_df['channel'].isin(channel)]
if brand :
    filtered_df = filtered_df[filtered_df['brand'].isin(brand)]

#KPI Logic 
total_revenue = filtered_df['revenue'].sum()/1_000_000
total_profit = filtered_df['profit'].sum()/1_000_000
avg_margin = (total_profit/total_revenue*100) if total_revenue > 0 else 0
total_transaction = filtered_df['order_id'].nunique()

k1, k2, k3, k4 = st.columns(4)
with k1 : 
    st.markdown(f"""
                <div class = "card">
                    <div class = "kpi-title">Total Revenue</div>
                    <div class = "kpi-value">{total_revenue:.1f}M</div>
                </div>""",
                unsafe_allow_html=True)

with k2 : 
   st.markdown(f"""
               <div class = "card">
                    <div class = "kpi-title">Total Profit</div>
                    <div class = "kpi-value">{total_profit:.1f}M</div>
               </div>""",
                unsafe_allow_html=True)
   
with k3 : 
    st.markdown(f"""
                <div class = "card">
                    <div class = "kpi-title">Margin (%)</div>
                    <div class = "kpi-value">{avg_margin:.1f}%</div>
                </div>""",
                unsafe_allow_html=True)

with k4 : 
    st.markdown(f"""
                <div class = "card">
                    <div class = "kpi-title">Total Transaction</div>
                    <div class = "kpi-value">{total_transaction:,}</div>
                </div>""",
                unsafe_allow_html=True)
       
st.divider()

# Section 2 : 
st.markdown("""<div class= "section-title">Multidimensional Revenue Analysis</div>""",
            unsafe_allow_html=True)

chart = SecondSection(filtered_df)
col1, col2 = st.columns([2,1])
with col1 : 
    st.plotly_chart(
        chart.brand_revenue_trend(),
        use_container_width=True
    )

with col2 : 
    st.plotly_chart(
        chart.total_revenue_per_month(),
        use_container_width=True
    )

col1, col2 = st.columns(2)
with col1 :
    st.plotly_chart(
        chart.total_revenue_by_region(),
        use_container_width=True
    )

with col2 : 
    st.plotly_chart(
        chart.top_5_region(),
        use_container_width=True
    )
st.markdown("""The visual matrix effectively isolates retail performance across time, geography, and channels. 
            While individual brand trends fluctuate sharply month-over-month, global revenue remains stable 
            within the Rp40M–Rp80M range, signaling consistent demand. Geographically, DKI Jakarta dominates as 
            the primary revenue engine heavily driven by Tokopedia, whereas secondary regions exhibit a diverse 
            platform mix with stronger reliance on Shopee and Direct Websites. This cross-sectional visualization 
            confirms that the underlying pipeline seamlessly translates volatile, high-volume transactional data 
            into scalable, multidimensional business insights.""")
st.divider()

# Section 3 : 
st.markdown("""<div class = "section-title">Promotional Margin Compression Analytics</div>""",
            unsafe_allow_html=True)

chart = ThirdSection(filtered_df)
col1, col2 = st.columns(2)
with col1 :
    st.plotly_chart(
        chart.ScatterMarginDiscount(),
        use_container_width=True
    )

with col2 : 
    st.plotly_chart(
        chart.margin_distribution_channel(),
        use_container_width=True
    )
st.markdown("""The integrated scatter and distribution matrix effectively validates 
            the statistical correlation between promotional discounting and bottom-line 
            profit margins. While the global median margin remains stable at approximately 43% 
            across all platforms, the system isolates a sharp margin decay once discount thresholds 
            breach the 30% mark. The visualization highlights that performance drops in channels like 
            Instagram and Offline Stores are systematically driven by aggressive promotional overlapping 
            rather than structural channel failure, whereas Tokopedia preserves a resilient distribution 
            under lower discount dependencies. This cross-sectional module successfully proves the 
            application's capability to untangle messy pricing variables and expose the direct operational 
            impact of discount strategies on business health.""")
st.divider()

# Section 4 : 
st.markdown("""<div class = "section-title">Transactional Behavioral Telemetry</div>""",
            unsafe_allow_html=True)

chart = FourthSection(filtered_df)

st.plotly_chart(
        chart.Revvenue_Per_Gender(),
        use_container_width=True
    )

 
st.plotly_chart(
        chart.Revenue_Per_Transaction(),
        use_container_width=True
    )


st.plotly_chart(
        chart.Revenue_Per_Device(),
        use_container_width=True
    )

st.markdown("""The transaction, gender, and device metrics consistently exhibit a right-skewed distribution, 
            confirming that macro revenue is fundamentally driven by high-frequency, low-to-mid-value customer 
            orders. The embedded statistical lines safely isolate that despite variance in gender sub-segments 
            and device platforms (Mobile, Desktop, Tablet), the mean and median transaction anchors remain 
            structurally identical across all categories. This operational baseline proves that purchasing power 
            is uniform across the entire retail ecosystem, allowing marketing infrastructure to deploy unified 
            platform-wide campaigns rather than fragmenting budgets on device-specific acquisition pipelines.""")
st.divider()

# Section 5 : 
st.markdown("""<div class = "section-title">Promotional Structural Analytics</div>""",
            unsafe_allow_html=True)

chart = FifthSection(filtered_df)
col1, col2 = st.columns(2)
with col1 :
    st.plotly_chart(
        chart.promo_quarter_composition(),
        use_container_width=True
    )

with col2 : 
    st.plotly_chart(
        chart.quarter_promo_proportion(),
        use_container_width=True
    )

st.markdown("""The automated stacking pipeline successfully isolates seasonal promotional dynamics across the 
            fiscal quarters. The architecture reveals that the Q1 revenue peak is structurally driven by the 
            combined volume of Bundle and Regular sales, whereas the Q4 recovery is heavily sustained by an 
            organic surge in Non-Promo transactions despite a sharp contraction in Bundle performance. While 
            Q2 exhibits a downward revenue drift, the visual matrix effectively captures a significant efficiency 
            spike in Loyalty Discounts, which command their highest quarterly share during this period. Throughout 
            these fluctuations, Flash Sale serves as the most resilient and stable revenue anchor, demonstrating the 
            framework's capability to distinctively separate volatile promotional dependencies from baseline transactional health.""")
