import streamlit as st
from module.load_css import load_css

st.set_page_config(
    page_title="About the Engineer",
    layout="wide"
)
load_css()

st.markdown('<div class="main-title fade-in">About the Engineer</div>', unsafe_allow_html=True)
st.divider()

col1, col2 = st.columns([1, 1.5])

with col1:
    st.subheader("⚡ Core Stack & Tooling")
    st.markdown("""
    - **Languages:** Python, SQL
    - **Data Infrastructure:** Docker Engine, SQLite, Power Query Engine (M Code)
    - **Analytics Stack:** Pandas Vectorization, Scikit-Learn, Plotly Architecture
    """)
    st.subheader("🌱 Background")
    st.markdown("""
    - **Learning Path:** 100% Self-Taught (Otodidak)
    - **Focus:** Data Infrastructure & Scalable Business Intelligence
    """)

with col2:
    st.subheader("The Self-Taught Mindset Behind Analytics Engineering")
    st.markdown("""
    I am a self-taught developer with a strong interest in analytics engineering, business intelligence, 
    and modular software design. My work focuses on transforming raw data into reliable analytical 
    systems through structured pipelines, maintainable codebases, and thoughtful visualization design.

    I believe data projects should be engineered with the same discipline applied to software products. Rather 
    than relying on hard-coded scripts and isolated notebooks, I favor modular architectures that 
    promote reusability, clarity, and long-term maintainability.

    This dashboard reflects that philosophy through independently designed data processing workflows, 
    machine learning components, and visualization frameworks. Built entirely through self-directed learning, 
    it represents my ongoing journey as a 17-year-old developer exploring the intersection of data analytics 
    and software engineering.

    ### 🤝 Engineering Custom Enterprise Dashboards
    If your team needs interactive analytics dashboards, streamlined data workflows, or tailored business 
    intelligence solutions, let's connect and discuss your next project.
    """)
    
    # Tombol CTA Kontrak Bisnis / Kontak Klien
    st.markdown("""
    <a href="mailto: arazifadhilah@gmail.com" target="_blank">
        <button style="
            background-color: #00C6A8;
            color: white;
            border: none;
            padding: 12px 26px;
            font-size: 16px;
            font-weight: bold;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 14px rgba(0, 198, 168, 0.3);
            transition: all 0.3s ease;">
            📩 Contact for Business Inquiries
        </button>
    </a>
    """, unsafe_allow_html=True)

