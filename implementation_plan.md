# ETL Pipeline - Fashion Studio Web Scraping

Build a complete ETL pipeline that scrapes product data from `https://fashion-studio.dicoding.dev/`, transforms it, and saves to CSV. Targeting **Advanced (4 pts)** on all 3 criteria.

## Proposed Changes

### Requirements

#### [MODIFY] [requirements.txt](file:///d:/all-my-coding-project/submission-pemda/requirements.txt)
Dependencies: `requests`, `beautifulsoup4`, `pandas`, `pytest-cov`.

---

### Extract Module

#### [MODIFY] [extract.py](file:///d:/all-my-coding-project/submission-pemda/utils/extract.py)
- `extract_page(page_num)` → scrape a single page, return list of product dicts
- `extract_all(total_pages=50)` → loop through all 50 pages, return combined list
- Each product dict: `{Title, Price, Rating, Colors, Size, Gender, Timestamp}`
- **Pagination**: root URL for page 1, `/page{n}` for pages 2–50
- **HTML selectors**: `.collection-card` → `.product-title`, `.price`, `p:nth-of-type(1-4)` for Rating/Colors/Size/Gender
- **Error handling**: try/except on HTTP requests and parsing

---

### Transform Module

#### [MODIFY] [transform.py](file:///d:/all-my-coding-project/submission-pemda/utils/transform.py)
- `transform(data)` → takes raw list of dicts, returns cleaned DataFrame
- **Steps**:
  1. Remove rows with Title = "Unknown Product"
  2. Remove rows with Price = "Price Unavailable" / invalid
  3. Remove rows with Rating = "Invalid Rating" / "Not Rated"
  4. Convert Price: strip `$`, float × 16000 → int/float in Rupiah
  5. Convert Rating: extract float from "4.8 / 5"
  6. Convert Colors: extract int from "3 Colors"
  7. Convert Size: strip "Size: " prefix
  8. Convert Gender: strip "Gender: " prefix
  9. Drop duplicates, drop nulls
  10. Set correct dtypes
- **Error handling**: try/except around transformations

---

### Load Module

#### [MODIFY] [load.py](file:///d:/all-my-coding-project/submission-pemda/utils/load.py)
- `load_to_csv(df, filepath)` → save DataFrame to CSV
- **Error handling**: try/except on file operations

---

### Pipeline Orchestrator

#### [MODIFY] [main.py](file:///d:/all-my-coding-project/submission-pemda/main.py)
- Call `extract_all()` → `transform()` → `load_to_csv()` sequentially
- Print progress info

---

### Unit Tests (targeting ≥80% coverage)

#### [MODIFY] [test_extract.py](file:///d:/all-my-coding-project/submission-pemda/tests/test_extract.py)
- Mock `requests.Session.get` to test `extract_page()` and `extract_all()`
- Test with valid HTML, empty HTML, error responses

#### [MODIFY] [test_transform.py](file:///d:/all-my-coding-project/submission-pemda/tests/test_transform.py)
- Test price conversion, rating parsing, color extraction, size/gender cleanup
- Test removal of invalid/null/duplicate data
- Test with edge cases

#### [MODIFY] [test_load.py](file:///d:/all-my-coding-project/submission-pemda/tests/test_load.py)
- Test CSV save with `tmp_path` fixture
- Test error handling

---

### Submission File

#### [MODIFY] [submission.txt](file:///d:/all-my-coding-project/submission-pemda/submission.txt)
Instructions for running the pipeline, tests, and coverage.

## Verification Plan

### Automated Tests
```bash
# Run unit tests
python -m pytest tests -v

# Run with coverage
python -m pytest tests --cov=utils --cov-report=term-missing
```

### Manual Verification
1. Run `python main.py` and verify `products.csv` is generated
2. Open CSV and spot-check: no nulls, no duplicates, prices in Rupiah, correct dtypes
