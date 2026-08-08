"""
data_split.py

Functions for splitting the loan approval dataset into
training and testing sets.
"""

import pandas as pd
from sklearn.model_selection import train_test_split


def split_data(
    df: pd.DataFrame,
    target_column: str = "Loan_Status",
    test_size: float = 0.2,
    random_state: int = 42
):
    """
    Split the dataset into training and testing sets.

    Parameters
    ----------
    df : pandas.DataFrame
        Preprocessed loan dataset.

    target_column : str
        Name of the target column.

    test_size : float
        Proportion of data used for testing.

    random_state : int
        Random seed for reproducibility.

    Returns
    -------
    X_train : pandas.DataFrame
        Training features.

    X_test : pandas.DataFrame
        Testing features.

    y_train : pandas.Series
        Training target.

    y_test : pandas.Series
        Testing target.
    """

    # Make a copy so the original DataFrame is not modified
    df = df.copy()

    # Remove Loan_ID because it is only an identifier
    if "Loan_ID" in df.columns:
        df = df.drop(columns=["Loan_ID"])

    # Separate features and target
    X = df.drop(columns=[target_column])
    y = df[target_column]

    # Split while preserving the target distribution
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y
    )

    return X_train, X_test, y_train, y_test