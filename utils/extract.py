import requests
from bs4 import BeautifulSoup
from datetime import datetime


BASE_URL = "https://fashion-studio.dicoding.dev/"


def extract_page(page_num, session=None):
    """Extract product data from a single page of the Fashion Studio website.

    Args:
        page_num (int): Page number to scrape (1-50).
        session (requests.Session, optional): HTTP session to use.

    Returns:
        list[dict]: List of product dictionaries scraped from the page.

    Raises:
        Exception: If the HTTP request fails or HTML parsing encounters an error.
    """
    try:
        if session is None:
            session = requests.Session()

        url = BASE_URL if page_num == 1 else f"{BASE_URL}page{page_num}"
        response = session.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        cards = soup.select(".collection-card")

        products = []
        timestamp = datetime.now().isoformat()

        for card in cards:
            try:
                title_el = card.select_one(".product-title")
                price_el = card.select_one(".price")
                paragraphs = card.select(".product-details p")

                title = title_el.get_text(strip=True) if title_el else None
                price = price_el.get_text(strip=True) if price_el else None
                rating = paragraphs[0].get_text(strip=True) if len(paragraphs) > 0 else None
                colors = paragraphs[1].get_text(strip=True) if len(paragraphs) > 1 else None
                size = paragraphs[2].get_text(strip=True) if len(paragraphs) > 2 else None
                gender = paragraphs[3].get_text(strip=True) if len(paragraphs) > 3 else None

                products.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating,
                    "Colors": colors,
                    "Size": size,
                    "Gender": gender,
                    "Timestamp": timestamp,
                })
            except Exception as e:
                print(f"[WARN] Error parsing a product card on page {page_num}: {e}")
                continue

        return products

    except requests.RequestException as e:
        print(f"[ERROR] Failed to fetch page {page_num}: {e}")
        return []
    except Exception as e:
        print(f"[ERROR] Unexpected error on page {page_num}: {e}")
        return []


def extract_all(total_pages=50, session=None):
    """Extract product data from all pages of the Fashion Studio website.

    Args:
        total_pages (int): Total number of pages to scrape (default 50).
        session (requests.Session, optional): HTTP session to use.

    Returns:
        list[dict]: Combined list of all product dictionaries.

    Raises:
        Exception: If an unexpected error occurs during the extraction loop.
    """
    try:
        if session is None:
            session = requests.Session()

        all_products = []
        for page in range(1, total_pages + 1):
            print(f"[INFO] Scraping page {page}/{total_pages}...")
            products = extract_page(page, session=session)
            all_products.extend(products)

        print(f"[INFO] Total products extracted: {len(all_products)}")
        return all_products

    except Exception as e:
        print(f"[ERROR] Unexpected error during extraction: {e}")
        return []
