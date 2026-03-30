import pandas as pd


def load_to_csv(df, filepath="products.csv"):
    """Save a DataFrame to a CSV file.

    Args:
        df (pandas.DataFrame): The DataFrame to save.
        filepath (str): Path to the output CSV file (default 'products.csv').

    Raises:
        ValueError: If the DataFrame is empty or not a valid DataFrame.
        IOError: If writing to the file fails.
    """
    try:
        if not isinstance(df, pd.DataFrame):
            raise ValueError("Input must be a pandas DataFrame.")
        if df.empty:
            raise ValueError("DataFrame is empty. Nothing to save.")

        df.to_csv(filepath, index=False)
        print(f"[INFO] Data saved to {filepath} ({len(df)} rows)")

    except ValueError as e:
        print(f"[ERROR] Validation error: {e}")
        raise
    except IOError as e:
        print(f"[ERROR] File I/O error: {e}")
        raise
    except Exception as e:
        print(f"[ERROR] Unexpected error saving to CSV: {e}")
        raise
