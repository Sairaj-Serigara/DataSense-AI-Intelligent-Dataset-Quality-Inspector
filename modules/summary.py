import pandas as pd


def get_dataset_summary(df):
    """Return overall dataset summary."""

    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage": round(
            df.memory_usage(deep=True).sum() / (1024 * 1024), 2
        ),
        "numeric_columns": len(df.select_dtypes(include="number").columns),
        "categorical_columns": len(
            df.select_dtypes(include=["object", "category"]).columns
        ),
    }


def get_column_summary(df):
    """Return summary of every column."""

    return pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum().values,
        "Unique Values": df.nunique().values,
    })