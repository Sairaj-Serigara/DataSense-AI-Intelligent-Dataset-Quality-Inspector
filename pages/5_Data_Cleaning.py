import streamlit as st

from modules.cleaner import (
    fill_missing_values,
    remove_duplicate_rows,
    remove_constant_columns
)

st.title("🧹 Data Cleaning")

if "dataset" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["dataset"]

st.success("Dataset Loaded")

st.write("Current Shape")

st.write(df.shape)

st.markdown("---")

if st.button("🧹 Fill Missing Values"):

    df = fill_missing_values(df)

    st.session_state["dataset"] = df

    st.success("Missing values handled.")

if st.button("🗑 Remove Duplicate Rows"):

    df = remove_duplicate_rows(df)

    st.session_state["dataset"] = df

    st.success("Duplicate rows removed.")

if st.button("📌 Remove Constant Columns"):

    df = remove_constant_columns(df)

    st.session_state["dataset"] = df

    st.success("Constant columns removed.")

st.markdown("---")

st.subheader("Preview")

st.dataframe(df.head(), use_container_width=True)