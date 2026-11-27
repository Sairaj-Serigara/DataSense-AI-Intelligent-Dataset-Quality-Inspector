import pandas as pd


def generate_recommendations(df):
    """
    Generate data quality recommendations.
    """

    recommendations = []

    total_rows = len(df)

    for column in df.columns:

        missing = df[column].isnull().sum()

        dtype = df[column].dtype

        unique = df[column].nunique()

        # -------------------------
        # Missing Values
        # -------------------------

        if missing > 0:

            percent = round((missing / total_rows) * 100, 2)

            if pd.api.types.is_numeric_dtype(dtype):

                recommendation = "Fill using Median"

                reason = (
                    "Numeric columns are usually better "
                    "filled using the median."
                )

                confidence = "95%"

            else:

                recommendation = "Fill using Mode"

                reason = (
                    "Categorical columns are usually filled "
                    "using the most frequent value."
                )

                confidence = "99%"

            recommendations.append({

                "Column": column,

                "Issue": f"{missing} Missing Values ({percent}%)",

                "Recommendation": recommendation,

                "Reason": reason,

                "Confidence": confidence

            })

        # -------------------------
        # Constant Column
        # -------------------------

        if unique == 1:

            recommendations.append({

                "Column": column,

                "Issue": "Constant Column",

                "Recommendation": "Drop Column",

                "Reason": (
                    "Only one unique value exists."
                ),

                "Confidence": "100%"

            })

        # -------------------------
        # Identifier Column
        # -------------------------

        if unique == total_rows:

            recommendations.append({

                "Column": column,

                "Issue": "Identifier Column",

                "Recommendation": "Exclude this column when training machine learning models.",

                "Reason": (
                    "Every row has a unique value."
                ),

                "Confidence": "90%"

            })

    return pd.DataFrame(recommendations)