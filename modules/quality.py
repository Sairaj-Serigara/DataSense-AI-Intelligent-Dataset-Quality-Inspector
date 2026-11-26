import pandas as pd


def detect_missing_values(df):
    """Return columns with missing values."""

    missing = df.isnull().sum()

    return missing[missing > 0]


def detect_duplicate_rows(df):
    """Return duplicate row count."""

    return int(df.duplicated().sum())


def detect_constant_columns(df):
    """Return columns containing only one unique value."""

    constant = []

    for column in df.columns:
        if df[column].nunique() == 1:
            constant.append(column)

    return constant