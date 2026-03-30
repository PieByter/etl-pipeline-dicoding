# ETL Pipeline - Walkthrough

## What Was Built

A modular ETL pipeline that scrapes product data from [Fashion Studio](https://fashion-studio.dicoding.dev/), cleans it, and saves to CSV.

### Files Created/Modified

| File | Purpose |
|------|---------|
| [extract.py](file:///d:/all-my-coding-project/submission-pemda/utils/extract.py) | Scrapes 50 pages, extracts Title/Price/Rating/Colors/Size/Gender/Timestamp |
| [transform.py](file:///d:/all-my-coding-project/submission-pemda/utils/transform.py) | Removes invalid data, converts price to Rupiah (×16000), cleans all columns |
| [load.py](file:///d:/all-my-coding-project/submission-pemda/utils/load.py) | Saves DataFrame to CSV |
| [main.py](file:///d:/all-my-coding-project/submission-pemda/main.py) | Orchestrates Extract → Transform → Load |
| [test_extract.py](file:///d:/all-my-coding-project/submission-pemda/tests/test_extract.py) | 13 tests with mock HTTP sessions |
| [test_transform.py](file:///d:/all-my-coding-project/submission-pemda/tests/test_transform.py) | 31 tests for all conversion helpers + main transform |
| [test_load.py](file:///d:/all-my-coding-project/submission-pemda/tests/test_load.py) | 7 tests for CSV save + error handling |
| [requirements.txt](file:///d:/all-my-coding-project/submission-pemda/requirements.txt) | Project dependencies |
| [submission.txt](file:///d:/all-my-coding-project/submission-pemda/submission.txt) | Run instructions |

## Verification Results

### Pipeline Output
- **Extracted**: 1000 products from 50 pages
- **After cleaning**: 867 rows (removed invalid, null, duplicate data)
- **Output**: `products.csv`

### Data Quality ✅
- **No nulls** in any column
- **No duplicates**
- **No "Unknown Product"** titles
- **Price** in Rupiah (float64)
- **Rating** as float (e.g., 4.5)
- **Colors** as integer (e.g., 3)
- **Size** without "Size: " prefix
- **Gender** without "Gender: " prefix
- **Timestamp** column included

### Test Results ✅
- **51/51 tests passed**
- **90% code coverage** (Advanced threshold: 80%)

| Module | Coverage |
|--------|----------|
| [extract.py](file:///d:/all-my-coding-project/submission-pemda/utils/extract.py) | 86% |
| [transform.py](file:///d:/all-my-coding-project/submission-pemda/utils/transform.py) | 95% |
| [load.py](file:///d:/all-my-coding-project/submission-pemda/utils/load.py) | 83% |
| **TOTAL** | **90%** |

## Expected Scoring

| Criteria | Target | Status |
|----------|--------|--------|
| 1: Modular ETL + Error Handling | Advanced (4 pts) | ✅ Separate files, error handling in every function, timestamp column |
| 2: Data Repository | Basic (2 pts) | ✅ CSV saved |
| 3: Unit Tests | Advanced (4 pts) | ✅ 90% coverage |

> [!NOTE]
> For Criteria 2 Skilled/Advanced, you'll need to add Google Sheets and/or PostgreSQL loading. The [google-sheet-api.json](file:///d:/all-my-coding-project/submission-pemda/google-sheet-api.json) service account file needs to be filled with your credentials.
