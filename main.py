from utils.extract import extract_all
from utils.transform import transform
from utils.load import load_to_csv


def main():
    """Run the ETL pipeline: Extract → Transform → Load."""

    # Extract
    print("=" * 50)
    print("STEP 1: EXTRACT")
    print("=" * 50)
    raw_data = extract_all(total_pages=50)
    print(f"Extracted {len(raw_data)} raw products.\n")

    # Transform
    print("=" * 50)
    print("STEP 2: TRANSFORM")
    print("=" * 50)
    cleaned_df = transform(raw_data)
    print(f"Cleaned data has {len(cleaned_df)} rows.\n")

    # Load
    print("=" * 50)
    print("STEP 3: LOAD")
    print("=" * 50)
    load_to_csv(cleaned_df, "products.csv")
    print("\nETL Pipeline completed successfully!")


if __name__ == "__main__":
    main()
