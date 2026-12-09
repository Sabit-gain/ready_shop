import pytest
from product import Product
from dataclasses import dataclass
from dataclasses import FrozenInstanceError


def test_product_is_frozen():
    p = Product("Молоко", 500)
    with pytest.raises(FrozenInstanceError):
        p.price = 1


def test_equal_products():
    assert Product("Молоко", 500) == Product("Молоко", 500)
    assert Product("Молоко", 500) != Product("Молоко", 600)


def test_product_is_hashable():
    d = {Product("Молоко", 500): 2}
    assert d[Product("Молоко", 500)] == 2

@dataclass(frozen=True)
class Product:
    name: str
    price: float

    category = "Товары"

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Название не может быть пустым")
        if not self.is_valid_price(self.price):
            raise ValueError("Цена должна быть положительным числом")
        object.__setattr__(self, "name", self.name.strip())

    def __str__(self):
        return f"Товар: {self.name}, Цена: {self.price}"

    @staticmethod
    def is_valid_price(price):
        return (
            isinstance(price, (int, float))
            and not isinstance(price, bool)
            and price > 0
        )

    @classmethod
    def show_category(cls):
        print(cls.category)

    @classmethod
    def change_category(cls, new_category):
        cls.category = new_category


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
