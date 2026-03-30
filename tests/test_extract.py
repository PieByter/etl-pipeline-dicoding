import pytest
from unittest.mock import patch, MagicMock, Mock
from utils.extract import extract_page, extract_all, BASE_URL


SAMPLE_HTML = """
<html><body>
<div class="collection-card">
  <div class="product-details">
    <h3 class="product-title">T-Shirt Basic</h3>
    <div class="price-container"><span class="price">$29.99</span></div>
    <p>Rating: ⭐ 4.5 / 5</p>
    <p>3 Colors</p>
    <p>Size: M</p>
    <p>Gender: Men</p>
  </div>
</div>
<div class="collection-card">
  <div class="product-details">
    <h3 class="product-title">Jacket Premium</h3>
    <div class="price-container"><span class="price">$99.50</span></div>
    <p>Rating: ⭐ 4.8 / 5</p>
    <p>5 Colors</p>
    <p>Size: L</p>
    <p>Gender: Women</p>
  </div>
</div>
</body></html>
"""

INVALID_HTML = """
<html><body>
<div class="collection-card">
  <div class="product-details">
    <h3 class="product-title">Unknown Product</h3>
    <div class="price-container"><span class="price">Price Unavailable</span></div>
    <p>Invalid Rating</p>
    <p>3 Colors</p>
    <p>Size: M</p>
    <p>Gender: Men</p>
  </div>
</div>
</body></html>
"""

EMPTY_HTML = "<html><body></body></html>"


class TestExtractPage:
    """Tests for the extract_page function."""

    @patch("utils.extract.requests.Session")
    def test_extract_page_valid_data(self, mock_session):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = SAMPLE_HTML
        mock_response.raise_for_status = Mock()
        mock_session.return_value.get.return_value = mock_response

        products = extract_page(1)

        assert len(products) == 2
        assert products[0]["Title"] == "T-Shirt Basic"
        assert products[0]["Price"] == "$29.99"
        assert products[0]["Rating"] == "Rating: ⭐ 4.5 / 5"
        assert products[0]["Colors"] == "3 Colors"
        assert products[0]["Size"] == "Size: M"
        assert products[0]["Gender"] == "Gender: Men"
        assert "Timestamp" in products[0]

    @patch("utils.extract.requests.Session")
    def test_extract_page_second_product(self, mock_session):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = SAMPLE_HTML
        mock_response.raise_for_status = Mock()
        mock_session.return_value.get.return_value = mock_response

        products = extract_page(1)

        assert products[1]["Title"] == "Jacket Premium"
        assert products[1]["Price"] == "$99.50"

    @patch("utils.extract.requests.Session")
    def test_extract_page_empty_html(self, mock_session):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = EMPTY_HTML
        mock_response.raise_for_status = Mock()
        mock_session.return_value.get.return_value = mock_response

        products = extract_page(1)
        assert len(products) == 0

    @patch("utils.extract.requests.Session")
    def test_extract_page_invalid_data(self, mock_session):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = INVALID_HTML
        mock_response.raise_for_status = Mock()
        mock_session.return_value.get.return_value = mock_response

        products = extract_page(1)
        assert len(products) == 1
        assert products[0]["Title"] == "Unknown Product"

    @patch("utils.extract.requests.Session")
    def test_extract_page_url_page1(self, mock_session):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = EMPTY_HTML
        mock_response.raise_for_status = Mock()
        mock_session.return_value.get.return_value = mock_response

        extract_page(1)
        mock_session.return_value.get.assert_called_once_with(BASE_URL)

    @patch("utils.extract.requests.Session")
    def test_extract_page_url_page2(self, mock_session):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = EMPTY_HTML
        mock_response.raise_for_status = Mock()
        mock_session.return_value.get.return_value = mock_response

        extract_page(2)
        mock_session.return_value.get.assert_called_once_with(f"{BASE_URL}page2")

    @patch("utils.extract.requests.Session")
    def test_extract_page_request_error(self, mock_session):
        import requests
        mock_session.return_value.get.side_effect = requests.RequestException("Connection error")

        products = extract_page(1)
        assert products == []

    @patch("utils.extract.requests.Session")
    def test_extract_page_unexpected_error(self, mock_session):
        mock_session.return_value.get.side_effect = Exception("Unexpected")

        products = extract_page(1)
        assert products == []

    @patch("utils.extract.requests.Session")
    def test_extract_page_with_provided_session(self, mock_session_cls):
        """Test that a provided session is used instead of creating a new one."""
        provided_session = Mock()
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = SAMPLE_HTML
        mock_response.raise_for_status = Mock()
        provided_session.get.return_value = mock_response

        products = extract_page(1, session=provided_session)

        assert len(products) == 2
        provided_session.get.assert_called_once_with(BASE_URL)
        mock_session_cls.assert_not_called()


class TestExtractAll:
    """Tests for the extract_all function."""

    @patch("utils.extract.extract_page")
    def test_extract_all_combines_pages(self, mock_extract_page):
        mock_extract_page.return_value = [
            {"Title": "Product", "Price": "$10", "Rating": "5", "Colors": "1", "Size": "S", "Gender": "Men", "Timestamp": "2024-01-01"}
        ]

        products = extract_all(total_pages=3)

        assert len(products) == 3
        assert mock_extract_page.call_count == 3

    @patch("utils.extract.extract_page")
    def test_extract_all_empty_pages(self, mock_extract_page):
        mock_extract_page.return_value = []

        products = extract_all(total_pages=5)
        assert len(products) == 0

    @patch("utils.extract.extract_page")
    def test_extract_all_default_pages(self, mock_extract_page):
        mock_extract_page.return_value = []

        extract_all()
        assert mock_extract_page.call_count == 50

    @patch("utils.extract.requests.Session")
    @patch("utils.extract.extract_page")
    def test_extract_all_creates_session(self, mock_extract_page, mock_session):
        mock_extract_page.return_value = []

        extract_all(total_pages=2)

        mock_session.assert_called_once()
