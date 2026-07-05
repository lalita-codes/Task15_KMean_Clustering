"""
This module preprocesses the dataset
by cleaning and scaling the features.
"""

import joblib
import pandas as pd

from sklearn.preprocessing import StandardScaler

from src.data_loader import load_data
from src.config import SCALER_PATH


def preprocess_data():
    """
    Loads and preprocesses the dataset.

    Returns:
        pd.DataFrame: Original DataFrame
        ndarray: Scaled feature matrix
    """

    try:
        # Load dataset
        df = load_data()

        if df is None:
            raise ValueError("Dataset could not be loaded.")

        print("\nChecking Missing Values...")
        print(df.isnull().sum())

        # Remove duplicate rows
        duplicate_count = df.duplicated().sum()

        if duplicate_count > 0:
            df = df.drop_duplicates()
            print(f"\nRemoved {duplicate_count} duplicate rows.")
        else:
            print("\nNo duplicate rows found.")

        # Scale features
        scaler = StandardScaler()

        scaled_data = scaler.fit_transform(df)

        # Save scaler
        joblib.dump(scaler, SCALER_PATH)

        print(f"\nScaler saved to:\n{SCALER_PATH}")

        print("\nData preprocessing completed successfully.")

        return df, scaled_data

    except ValueError as error:
        print(f"\nValue Error: {error}")

    except Exception as error:
        print(f"\nUnexpected Error: {error}")

    return None, None


if __name__ == "__main__":

    dataframe, scaled_features = preprocess_data()

    if dataframe is not None:
        print("\nOriginal Shape:", dataframe.shape)
        print("Scaled Shape:", scaled_features.shape)