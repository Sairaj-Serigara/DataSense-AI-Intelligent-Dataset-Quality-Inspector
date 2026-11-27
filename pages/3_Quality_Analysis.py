import streamlit as st

from modules.summary import get_dataset_summary, get_column_summary
from modules.quality import (
    detect_missing_values,
    detect_duplicate_rows,
    detect_constant_columns,
    detect_duplicate_columns,
    detect_high_cardinality
)

st.title("🔍 Quality Analysis")

# Check if dataset is uploaded
if "dataset" not in st.session_state:
    st.warning("⚠️ Please upload a dataset first.")
    st.stop()

df = st.session_state["dataset"]

# ----------------------------
# Dataset Summary
# ----------------------------

summary = get_dataset_summary(df)

st.header("📊 Dataset Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Rows", summary["rows"])

with col2:
    st.metric("Columns", summary["columns"])

with col3:
    st.metric("Memory (MB)", summary["memory_usage"])

col4, col5, col6 = st.columns(3)

with col4:
    st.metric("Missing Values", summary["missing_values"])

with col5:
    st.metric("Duplicate Rows", summary["duplicate_rows"])

with col6:
    st.metric("Numeric Columns", summary["numeric_columns"])

st.metric("Categorical Columns", summary["categorical_columns"])

st.markdown("---")

# ----------------------------
# Column Summary
# ----------------------------

st.header("📋 Column Summary")

st.dataframe(
    get_column_summary(df),
    use_container_width=True
)

st.markdown("---")

# ----------------------------
# Quality Checks
# ----------------------------

st.header("🔍 Quality Checks")

# Missing Values
st.subheader("🟡 Missing Values")

missing = detect_missing_values(df)

if missing.empty:
    st.success("✅ No missing values found.")
else:
    st.dataframe(missing, use_container_width=True)

# Duplicate Rows
st.subheader("🔵 Duplicate Rows")

duplicate_rows = detect_duplicate_rows(df)

st.metric("Duplicate Rows", duplicate_rows)

# Constant Columns
st.subheader("🟣 Constant Columns")

constant_columns = detect_constant_columns(df)

if constant_columns:
    st.warning(f"{len(constant_columns)} constant column(s) found.")
    st.write(constant_columns)
else:
    st.success("✅ No constant columns found.")

# Duplicate Columns
st.subheader("🟠 Duplicate Columns")

duplicate_columns = detect_duplicate_columns(df)

if duplicate_columns:
    st.warning(f"{len(duplicate_columns)} duplicate column(s) found.")
    st.write(duplicate_columns)
else:
    st.success("✅ No duplicate columns found.")

# High Cardinality
st.subheader("🟢 High Cardinality Columns")

high_cardinality = detect_high_cardinality(df)

if high_cardinality:
    st.warning(f"{len(high_cardinality)} high-cardinality column(s) found.")
    st.write(high_cardinality)
else:
    st.success("✅ No high-cardinality columns found.")