"""
This module loads the Wholesale Customers dataset
and displays basic information.
"""

import os
import pandas as pd

from src.config import DATA_PATH


def load_data():
    """
    Loads the dataset from the configured path.

    Returns:
        pd.DataFrame: Loaded dataset.
    """

    try:
        # Check whether the dataset exists
        if not os.path.exists(DATA_PATH):
            raise FileNotFoundError(
                f"Dataset not found at:\n{DATA_PATH}"
            )

        # Load dataset
        df = pd.read_csv(DATA_PATH)

        print("=" * 50)
        print("Dataset Loaded Successfully")
        print("=" * 50)

        print(f"\nShape : {df.shape}")

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nFirst Five Rows:")
        print(df.head())

        return df

    except FileNotFoundError as error:
        print(f"\nFile Error: {error}")

    except pd.errors.EmptyDataError:
        print("\nError: Dataset is empty.")

    except pd.errors.ParserError:
        print("\nError: Unable to parse CSV file.")

    except Exception as error:
        print(f"\nUnexpected Error: {error}")

    return None


if __name__ == "__main__":

    dataset = load_data()