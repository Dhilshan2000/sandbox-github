import pytest
from src.service import calculate_discount, format_user_summary

def test_calculate_discount_valid():
    assert calculate_discount(100.0, 20.0) == 80.0
    assert calculate_discount(50.0, 0.0) == 50.0
    assert calculate_discount(50.0, 100.0) == 0.0

def test_calculate_discount_invalid_price():
    with pytest.raises(ValueError):
        calculate_discount(-10.0, 10.0)

def test_calculate_discount_invalid_percent():
    with pytest.raises(ValueError):
        calculate_discount(100.0, 150.0)

def test_format_user_summary():
    assert format_user_summary("Dhilshan", "dhilshan@example.com", "developer") == "Dhilshan <dhilshan@example.com> - [DEVELOPER]"
