import streamlit as st
import pandas as pd

st.title("📁 Upload Dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV or Excel file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    # Read dataset
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    # Store dataset in session
    st.session_state["dataset"] = df
    st.session_state["filename"] = uploaded_file.name

    st.success("✅ Dataset uploaded successfully!")

    # File Information
    st.subheader("📄 File Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    with col3:
        memory = df.memory_usage(deep=True).sum() / (1024 * 1024)
        st.metric("Memory", f"{memory:.2f} MB")

    st.subheader("👀 Dataset Preview")
    st.dataframe(df.head(10), use_container_width=True)