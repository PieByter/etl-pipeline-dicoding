import pandas as pd


EXCHANGE_RATE = 16000


def transform(data):
    """Transform raw product data into a clean DataFrame.

    Applies the following transformations:
    - Remove invalid products (Unknown Product, Price Unavailable, Invalid Rating, Not Rated).
    - Convert Price from USD string to Rupiah (float).
    - Convert Rating from 'Rating: ⭐ X.X / 5' to float.
    - Convert Colors from 'X Colors' to int.
    - Strip 'Size: ' prefix from Size column.
    - Strip 'Gender: ' prefix from Gender column.
    - Drop duplicates and null rows.

    Args:
        data (list[dict]): Raw list of product dictionaries from extraction.

    Returns:
        pandas.DataFrame: Cleaned and transformed DataFrame.

    Raises:
        ValueError: If the input data is empty or not a list.
        Exception: If any transformation step fails.
    """
    try:
        if not data or not isinstance(data, list):
            raise ValueError("Input data must be a non-empty list of dictionaries.")

        df = pd.DataFrame(data)

        # Remove invalid titles
        df = df[df["Title"].str.lower() != "unknown product"]

        # Remove invalid prices
        df = df[df["Price"].str.lower() != "price unavailable"]

        # Remove invalid ratings
        df = df[
            ~df["Rating"]
            .str.lower()
            .isin(["invalid rating", "not rated", "rating: invalid rating"])
        ]

        # Drop rows with any null values
        df = df.dropna()

        # Transform Price: "$XX.XX" -> float in Rupiah
        df["Price"] = df["Price"].apply(_convert_price)

        # Transform Rating: "Rating: ⭐ 4.8 / 5" -> 4.8 (float)
        df["Rating"] = df["Rating"].apply(_convert_rating)

        # Transform Colors: "3 Colors" -> 3 (int)
        df["Colors"] = df["Colors"].apply(_convert_colors)

        # Transform Size: "Size: M" -> "M"
        df["Size"] = df["Size"].apply(_convert_size)

        # Transform Gender: "Gender: Women" -> "Women"
        df["Gender"] = df["Gender"].apply(_convert_gender)

        # Drop any rows that became null during transformation
        df = df.dropna()

        # Drop duplicates
        df = df.drop_duplicates()

        # Reset index
        df = df.reset_index(drop=True)

        print(f"[INFO] Transformation complete. Rows remaining: {len(df)}")
        return df

    except ValueError as e:
        print(f"[ERROR] Validation error during transformation: {e}")
        raise
    except Exception as e:
        print(f"[ERROR] Unexpected error during transformation: {e}")
        raise


def _convert_price(price_str):
    """Convert price string from USD to Rupiah.

    Args:
        price_str (str): Price string e.g. '$29.99'.

    Returns:
        float: Price in Rupiah, or None if conversion fails.
    """
    try:
        cleaned = price_str.replace("$", "").replace(",", "").strip()
        return float(cleaned) * EXCHANGE_RATE
    except (ValueError, AttributeError):
        return None


def _convert_rating(rating_str):
    """Convert rating string to float.

    Args:
        rating_str (str): Rating string e.g. 'Rating: ⭐ 4.8 / 5'.

    Returns:
        float: Rating value, or None if conversion fails.
    """
    try:
        # Handle formats like "Rating: ⭐ 4.8 / 5" or "4.8 / 5"
        cleaned = rating_str.replace("Rating:", "").replace("⭐", "").strip()
        if "/" in cleaned:
            cleaned = cleaned.split("/")[0].strip()
        return float(cleaned)
    except (ValueError, AttributeError):
        return None


def _convert_colors(color_str):
    """Convert color string to integer.

    Args:
        color_str (str): Color string e.g. '3 Colors'.

    Returns:
        int: Number of colors, or None if conversion fails.
    """
    try:
        cleaned = color_str.replace("Colors", "").replace("Color", "").strip()
        return int(cleaned)
    except (ValueError, AttributeError):
        return None


def _convert_size(size_str):
    """Strip 'Size: ' prefix from size string.

    Args:
        size_str (str): Size string e.g. 'Size: M'.

    Returns:
        str: Size value without prefix.
    """
    try:
        return size_str.replace("Size:", "").strip()
    except AttributeError:
        return None


def _convert_gender(gender_str):
    """Strip 'Gender: ' prefix from gender string.

    Args:
        gender_str (str): Gender string e.g. 'Gender: Women'.

    Returns:
        str: Gender value without prefix.
    """
    try:
        return gender_str.replace("Gender:", "").strip()
    except AttributeError:
        return None
