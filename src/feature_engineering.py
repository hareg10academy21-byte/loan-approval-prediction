"""
encoding.py

This module converts categorical features into numerical values
that Machine Learning algorithms can understand.
"""

import pandas as pd


def encode_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Encode categorical features into numerical values.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned Loan Approval dataset.

    Returns
    -------
    pandas.DataFrame
        DataFrame with categorical features encoded.
    """

    # Make a copy so the original dataframe is not modified
    df = df.copy()

    # ---------------------------------------------------------
    # Gender
    # Male   -> 1
    # Female -> 0
    # ---------------------------------------------------------

    df["Gender"] = df["Gender"].map({
        "Male": 1,
        "Female": 0
    })

    # ---------------------------------------------------------
    # Married
    # Yes -> 1
    # No  -> 0
    # ---------------------------------------------------------

    df["Married"] = df["Married"].map({
        "Yes": 1,
        "No": 0
    })

    # ---------------------------------------------------------
    # Education
    # Graduate     -> 1
    # Not Graduate -> 0
    # ---------------------------------------------------------

    df["Education"] = df["Education"].map({
        "Graduate": 1,
        "Not Graduate": 0
    })

    # ---------------------------------------------------------
    # Self Employed
    # Yes -> 1
    # No  -> 0
    # ---------------------------------------------------------

    df["Self_Employed"] = df["Self_Employed"].map({
        "Yes": 1,
        "No": 0
    })

    # ---------------------------------------------------------
    # Dependents
    # 0  -> 0
    # 1  -> 1
    # 2  -> 2
    # 3+ -> 3
    # ---------------------------------------------------------

    df["Dependents"] = df["Dependents"].replace({
        "3+": 3
    })

    df["Dependents"] = df["Dependents"].astype(int)

    # ---------------------------------------------------------
    # Property Area
    #
    # We use one-hot encoding because Rural, Semiurban,
    # and Urban do NOT have a natural numerical order.
    # ---------------------------------------------------------

    df = pd.get_dummies(
        df,
        columns=["Property_Area"],
        drop_first=True,
        dtype=int
    )

    # ---------------------------------------------------------
    # Loan Status
    # Y -> 1
    # N -> 0
    #
    # This is our target variable.
    # ---------------------------------------------------------

    if "Loan_Status" in df.columns:
        df["Loan_Status"] = df["Loan_Status"].map({
            "Y": 1,
            "N": 0
        })

    return df