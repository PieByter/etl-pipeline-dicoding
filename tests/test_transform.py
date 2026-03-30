import pytest
import pandas as pd
from utils.transform import (
    transform,
    _convert_price,
    _convert_rating,
    _convert_colors,
    _convert_size,
    _convert_gender,
    EXCHANGE_RATE,
)


def _make_product(title="T-Shirt", price="$29.99", rating="Rating: ⭐ 4.5 / 5",
                  colors="3 Colors", size="Size: M", gender="Gender: Men",
                  timestamp="2024-01-01T00:00:00"):
    """Helper to create a product dict with defaults."""
    return {
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Colors": colors,
        "Size": size,
        "Gender": gender,
        "Timestamp": timestamp,
    }


class TestConvertPrice:
    """Tests for the _convert_price helper."""

    def test_normal_price(self):
        assert _convert_price("$29.99") == 29.99 * EXCHANGE_RATE

    def test_price_with_comma(self):
        assert _convert_price("$1,299.99") == 1299.99 * EXCHANGE_RATE

    def test_price_no_dollar(self):
        assert _convert_price("29.99") == 29.99 * EXCHANGE_RATE

    def test_invalid_price(self):
        assert _convert_price("Price Unavailable") is None

    def test_price_none(self):
        assert _convert_price(None) is None


class TestConvertRating:
    """Tests for the _convert_rating helper."""

    def test_full_format(self):
        assert _convert_rating("Rating: ⭐ 4.5 / 5") == 4.5

    def test_short_format(self):
        assert _convert_rating("4.8 / 5") == 4.8

    def test_invalid_rating(self):
        assert _convert_rating("Invalid Rating") is None

    def test_rating_none(self):
        assert _convert_rating(None) is None


class TestConvertColors:
    """Tests for the _convert_colors helper."""

    def test_multiple_colors(self):
        assert _convert_colors("3 Colors") == 3

    def test_single_color(self):
        assert _convert_colors("1 Color") == 1

    def test_invalid_colors(self):
        assert _convert_colors("Many Colors") is None

    def test_colors_none(self):
        assert _convert_colors(None) is None


class TestConvertSize:
    """Tests for the _convert_size helper."""

    def test_with_prefix(self):
        assert _convert_size("Size: M") == "M"

    def test_without_prefix(self):
        assert _convert_size("XL") == "XL"

    def test_size_none(self):
        assert _convert_size(None) is None


class TestConvertGender:
    """Tests for the _convert_gender helper."""

    def test_with_prefix(self):
        assert _convert_gender("Gender: Women") == "Women"

    def test_without_prefix(self):
        assert _convert_gender("Men") == "Men"

    def test_gender_none(self):
        assert _convert_gender(None) is None


class TestTransform:
    """Tests for the main transform function."""

    def test_basic_transform(self):
        data = [_make_product()]
        df = transform(data)

        assert len(df) == 1
        assert df.iloc[0]["Title"] == "T-Shirt"
        assert df.iloc[0]["Price"] == 29.99 * EXCHANGE_RATE
        assert df.iloc[0]["Rating"] == 4.5
        assert df.iloc[0]["Colors"] == 3
        assert df.iloc[0]["Size"] == "M"
        assert df.iloc[0]["Gender"] == "Men"

    def test_removes_unknown_product(self):
        data = [_make_product(), _make_product(title="Unknown Product")]
        df = transform(data)
        assert len(df) == 1
        assert df.iloc[0]["Title"] == "T-Shirt"

    def test_removes_price_unavailable(self):
        data = [_make_product(), _make_product(price="Price Unavailable")]
        df = transform(data)
        assert len(df) == 1

    def test_removes_invalid_rating(self):
        data = [_make_product(), _make_product(rating="Invalid Rating")]
        df = transform(data)
        assert len(df) == 1

    def test_removes_not_rated(self):
        data = [_make_product(), _make_product(rating="Not Rated")]
        df = transform(data)
        assert len(df) == 1

    def test_removes_duplicates(self):
        data = [_make_product(), _make_product()]
        df = transform(data)
        assert len(df) == 1

    def test_removes_nulls(self):
        data = [_make_product(), _make_product(title=None)]
        df = transform(data)
        assert len(df) == 1

    def test_empty_list_raises(self):
        with pytest.raises(ValueError):
            transform([])

    def test_non_list_raises(self):
        with pytest.raises(ValueError):
            transform("not a list")

    def test_none_raises(self):
        with pytest.raises(ValueError):
            transform(None)

    def test_multiple_valid_products(self):
        data = [
            _make_product(title="Product A", price="$10.00", rating="Rating: ⭐ 3.0 / 5"),
            _make_product(title="Product B", price="$20.00", rating="Rating: ⭐ 4.0 / 5"),
        ]
        df = transform(data)
        assert len(df) == 2

    def test_timestamp_preserved(self):
        data = [_make_product(timestamp="2024-06-15T12:00:00")]
        df = transform(data)
        assert df.iloc[0]["Timestamp"] == "2024-06-15T12:00:00"

    def test_dtypes(self):
        data = [_make_product()]
        df = transform(data)
        assert df["Price"].dtype == float
        assert df["Rating"].dtype == float
        assert df["Title"].dtype == object
        assert df["Size"].dtype == object
        assert df["Gender"].dtype == object
