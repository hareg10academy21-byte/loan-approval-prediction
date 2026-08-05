"""
preprocessing.py

This module contains functions for cleaning and preprocessing
the Loan Approval dataset before training a machine learning model.
"""

import pandas as pd


def fill_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Fill missing values in the dataset.

    Strategy:
    ---------
    - Gender -> Mode
    - Married -> Mode
    - Dependents -> Mode
    - Self_Employed -> Mode
    - LoanAmount -> Median
    - Loan_Amount_Term -> Mode

    Parameters
    ----------
    df : pandas.DataFrame
        Original dataset.

    Returns
    -------
    pandas.DataFrame
        Dataset with missing values filled.
    """

    # Copy the dataframe to avoid modifying the original
    df = df.copy()

    # Fill categorical columns using mode
    df["gender"] = df["gender"].fillna(df["gender"].mode()[0])
    df["married"] = df["married"].fillna(df["married"].mode()[0])
    df["dependents"] = df["dependents"].fillna(df["dependents"].mode()[0])
    df["self_employed"] = df["self_employed"].fillna(
        df["self_employed"].mode()[0]
    )

    # Fill numerical column using median
    df["loanamount"] = df["loanamount"].fillna(
        df["loanamount"].median()
    )

    # Fill loan term using mode
    df["loan_amount_term"] = df["loan_amount_term"].fillna(
        df["loan_amount_term"].mode()[0]
    )

    return df