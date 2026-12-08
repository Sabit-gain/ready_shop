import pytest
from product import Product


@pytest.mark.parametrize("bad_price", [-1, 0, "10", None, True])
def test_bad_prices(bad_price):
    with pytest.raises(ValueError):
        Product("Хлеб", bad_price)


def test_empty_name():
    with pytest.raises(ValueError):
        Product("", 100)


def test_whitespace_name():
    with pytest.raises(ValueError):
        Product("   ", 100)


def test_name_is_stripped():
    assert Product("  Молоко ", 500).name == "Молоко"

def test_price_is_float():
    p = Product("Сыр", 0.5)
    assert p.price == 0.5

def test_price_none():
    with pytest.raises(ValueError):
        Product("Хлеб", None)

def test_name_int():
    with pytest.raises(ValueError):
        Product(123, 100)
