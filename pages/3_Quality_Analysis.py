import streamlit as st

from modules.summary import get_dataset_summary, get_column_summary
from modules.quality import (
    detect_missing_values,
    detect_duplicate_rows,
    detect_constant_columns,
)

st.title("🔍 Quality Analysis")

if "dataset" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["dataset"]

summary = get_dataset_summary(df)

st.subheader("Dataset Summary")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Rows", summary["rows"])

with c2:
    st.metric("Columns", summary["columns"])

with c3:
    st.metric("Memory (MB)", summary["memory_usage"])

c4, c5, c6 = st.columns(3)

with c4:
    st.metric("Missing Values", summary["missing_values"])

with c5:
    st.metric("Duplicate Rows", summary["duplicate_rows"])

with c6:
    st.metric("Numeric Columns", summary["numeric_columns"])

st.metric(
    "Categorical Columns",
    summary["categorical_columns"]
)

st.markdown("---")

st.subheader("Column Summary")

st.dataframe(
    get_column_summary(df),
    use_container_width=True
)

st.markdown("---")
st.subheader("🔍 Quality Issues")

missing = detect_missing_values(df)

if len(missing) == 0:
    st.success("✅ No missing values found.")
else:
    st.warning("Missing Values Found")
    st.dataframe(
        missing.rename("Missing Count"),
        use_container_width=True
    )

duplicate_rows = detect_duplicate_rows(df)

st.info(f"Duplicate Rows: {duplicate_rows}")

constant_columns = detect_constant_columns(df)

if constant_columns:
    st.warning("Constant Columns")
    st.write(constant_columns)
else:
    st.success("No Constant Columns")