import pandas as pd


def fill_missing_values(df):
    """
    Fill missing values:
    - Numeric -> Median
    - Categorical -> Mode
    """

    cleaned = df.copy()

    for column in cleaned.columns:

        if cleaned[column].isnull().sum() == 0:
            continue

        if pd.api.types.is_numeric_dtype(cleaned[column]):

            cleaned[column] = cleaned[column].fillna(
                cleaned[column].median()
            )

        else:

            mode = cleaned[column].mode()

            if not mode.empty:
                cleaned[column] = cleaned[column].fillna(mode[0])

    return cleaned


def remove_duplicate_rows(df):
    """Remove duplicate rows."""

    return df.drop_duplicates()


def remove_constant_columns(df):
    """Remove columns having only one unique value."""

    constant = []

    for column in df.columns:

        if df[column].nunique(dropna=False) == 1:
            constant.append(column)

    return df.drop(columns=constant)