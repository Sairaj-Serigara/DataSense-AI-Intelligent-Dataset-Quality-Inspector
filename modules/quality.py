import pandas as pd


def detect_missing_values(df):
    """Return columns with missing values and percentage."""

    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if missing.empty:
        return pd.DataFrame()

    result = pd.DataFrame({
        "Column": missing.index,
        "Missing Count": missing.values,
        "Missing %": (
            (missing.values / len(df)) * 100
        ).round(2)
    })

    return result


def detect_duplicate_rows(df):
    """Return duplicate row count."""

    return int(df.duplicated().sum())


def detect_constant_columns(df):
    """Return columns having only one unique value."""

    constant = []

    for column in df.columns:
        if df[column].nunique(dropna=False) == 1:
            constant.append(column)

    return constant


def detect_duplicate_columns(df):
    """Return duplicate columns."""

    duplicate = []

    columns = df.columns

    for i in range(len(columns)):
        for j in range(i + 1, len(columns)):
            if df.iloc[:, i].equals(df.iloc[:, j]):
                duplicate.append(columns[j])

    return duplicate


def detect_high_cardinality(df, threshold=0.8):
    """
    Detect categorical columns having many unique values.
    """

    high = []

    for column in df.select_dtypes(include=["object"]).columns:

        ratio = df[column].nunique() / len(df)

        if ratio > threshold:
            high.append(column)

    return high