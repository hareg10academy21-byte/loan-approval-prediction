"""
preprocessing.py

This module contains functions for cleaning and preprocessing
the Loan Approval dataset before training a machine learning model.
"""

import pandas as pd


def fill_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Fill missing values in the Loan Approval dataset.

    Missing-value strategy:
    - Gender -> Mode
    - Married -> Mode
    - Dependents -> Mode
    - Self_Employed -> Mode
    - LoanAmount -> Median
    - Loan_Amount_Term -> Mode
    - Credit_History -> Mode

    Parameters
    ----------
    df : pandas.DataFrame
        Original Loan Approval dataset.

    Returns
    -------
    pandas.DataFrame
        Dataset with missing values filled.
    """

    # Make a copy so we don't modify the original dataframe
    df = df.copy()

    # ---------------------------------------------------------
    # Categorical columns: fill missing values with mode
    # ---------------------------------------------------------

    categorical_columns = [
        "Gender",
        "Married",
        "Dependents",
        "Self_Employed",
        "Credit_History"
    ]

    for column in categorical_columns:
        if df[column].isnull().any():
            df[column] = df[column].fillna(
                df[column].mode()[0]
            )

    # ---------------------------------------------------------
    # Numerical column: fill LoanAmount with median
    # ---------------------------------------------------------

    if df["LoanAmount"].isnull().any():
        df["LoanAmount"] = df["LoanAmount"].fillna(
            df["LoanAmount"].median()
        )

    # ---------------------------------------------------------
    # Loan term: fill missing values with mode
    # ---------------------------------------------------------

    if df["Loan_Amount_Term"].isnull().any():
        df["Loan_Amount_Term"] = df["Loan_Amount_Term"].fillna(
            df["Loan_Amount_Term"].mode()[0]
        )

    return df