import pytest
import pandas as pd
import os
from utils.load import load_to_csv


class TestLoadToCsv:
    """Tests for the load_to_csv function."""

    def test_save_csv_success(self, tmp_path):
        df = pd.DataFrame({
            "Title": ["T-Shirt"],
            "Price": [479840.0],
            "Rating": [4.5],
            "Colors": [3],
            "Size": ["M"],
            "Gender": ["Men"],
            "Timestamp": ["2024-01-01T00:00:00"],
        })
        filepath = str(tmp_path / "output.csv")
        load_to_csv(df, filepath)

        assert os.path.exists(filepath)
        loaded = pd.read_csv(filepath)
        assert len(loaded) == 1
        assert loaded.iloc[0]["Title"] == "T-Shirt"

    def test_save_csv_multiple_rows(self, tmp_path):
        df = pd.DataFrame({
            "Title": ["Product A", "Product B"],
            "Price": [160000.0, 320000.0],
            "Rating": [3.0, 4.5],
            "Colors": [2, 5],
            "Size": ["S", "L"],
            "Gender": ["Men", "Women"],
            "Timestamp": ["2024-01-01", "2024-01-01"],
        })
        filepath = str(tmp_path / "output.csv")
        load_to_csv(df, filepath)

        loaded = pd.read_csv(filepath)
        assert len(loaded) == 2

    def test_empty_dataframe_raises(self, tmp_path):
        df = pd.DataFrame()
        filepath = str(tmp_path / "output.csv")

        with pytest.raises(ValueError, match="empty"):
            load_to_csv(df, filepath)

    def test_non_dataframe_raises(self, tmp_path):
        filepath = str(tmp_path / "output.csv")

        with pytest.raises(ValueError, match="pandas DataFrame"):
            load_to_csv("not a dataframe", filepath)

    def test_invalid_path_raises(self):
        df = pd.DataFrame({"A": [1]})

        with pytest.raises((IOError, OSError, PermissionError)):
            load_to_csv(df, "/nonexistent/directory/file.csv")

    def test_csv_content_correct(self, tmp_path):
        df = pd.DataFrame({
            "Title": ["Jacket"],
            "Price": [1592000.0],
            "Rating": [4.8],
            "Colors": [5],
            "Size": ["L"],
            "Gender": ["Women"],
            "Timestamp": ["2024-06-15T12:00:00"],
        })
        filepath = str(tmp_path / "output.csv")
        load_to_csv(df, filepath)

        loaded = pd.read_csv(filepath)
        assert loaded.iloc[0]["Price"] == 1592000.0
        assert loaded.iloc[0]["Rating"] == 4.8
        assert loaded.iloc[0]["Colors"] == 5

    def test_csv_no_index_column(self, tmp_path):
        df = pd.DataFrame({"Title": ["Test"], "Price": [100.0]})
        filepath = str(tmp_path / "output.csv")
        load_to_csv(df, filepath)

        loaded = pd.read_csv(filepath)
        assert "Unnamed: 0" not in loaded.columns
