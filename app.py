import streamlit as st

st.set_page_config(
    page_title="DataSense AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🤖 DataSense AI")
st.subheader("Intelligent Dataset Quality Inspector")

st.markdown("---")

st.write("""
Welcome to **DataSense AI** 👋

This application helps you:

- 📁 Upload CSV or Excel datasets
- 📊 Analyze dataset quality
- 🔍 Detect missing values, duplicates and outliers
- 🤖 Get AI-powered recommendations
- 🧹 Clean datasets
- 📈 Visualize data
- ⭐ Calculate a Dataset Quality Score
- 📄 Generate downloadable reports
""")

st.markdown("---")

st.info("👈 Select **'Upload Dataset'** from the sidebar to begin.")

st.markdown("---")

st.subheader("🚀 Project Workflow")

st.markdown("""
1. 📁 Upload Dataset
2. 📊 View Dataset Overview
3. 🔍 Perform Quality Analysis
4. 🤖 Get AI Recommendations
5. 🧹 Apply Data Cleaning
6. 📈 Explore Visualizations
7. ⭐ View Dataset Quality Score
8. 📄 Download Reports
""")