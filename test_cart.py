import json

import pytest

from cart import Cart
from product import Product

@pytest.fixture
def cart():
    return Cart()

@pytest.fixture
def milk():
    return Product("Молоко", 500)

@pytest.fixture
def phone():
    return Product("Телефон", 150000)

def test_get_total(cart, milk, phone):
    cart.add_product(phone)
    cart.add_product(milk)
    cart.add_product(milk)
    assert cart.get_total() == 151000

def test_add_product(cart, milk):
    cart.add_product(milk)
    assert len(cart) == 1
    assert cart.items[milk] == 1

def test_remove_product(cart, milk):
    cart.add_product(milk)
    cart.add_product(milk)
    cart.remove_product(milk)
    assert len(cart) == 1
    assert cart.items[milk] == 1

def test_remove_product_not_in_cart(cart, milk):
    assert cart.remove_product(milk) is False
    assert len(cart) == 0

def test_clear_cart(cart, milk):
    cart.add_product(milk)
    cart.clear_cart()
    assert len(cart) == 0
    assert cart.is_empty() is True

@pytest.fixture
def cart():
    return Cart()

def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

def cart_with_milk():
    cart = Cart()
    cart.add_product(Product("Молоко", 500))
    return cart

def test_load_broken_json_keeps_cart(tmp_path):
    f = tmp_path / "bad.json"
    f.write_text("{ not json}", encoding="utf-8")
    cart = cart_with_milk()
    with pytest.raises(ValueError):
        cart.load_from_file(f)
    assert cart.items == {Product("Молоко", 500): 1}

def test_load_not_a_list_keeps_cart(tmp_path):
    f = tmp_path / "dict.json"
    write_json(f, {"a": 1})
    cart = cart_with_milk()
    with pytest.raises(ValueError):
        cart.load_from_file(f)
    assert cart.items == {Product("Молоко", 500): 1}

def test_load_skips_invalid_items(tmp_path):
    f = tmp_path / "invalid.json"
    write_json(f, [
        {"name": "Хлеб", "price": -5, "quantity": 1},
        {"name": "", "price": 100, "quantity": 1},
        {"name": "Сыр", "price": 300, "quantity": 0},
        {"name": "Масло", "price": 400, "quantity": True},
        {"name": "Чай", "price": 200, "quantity": 3},
    ])
    cart = cart_with_milk()
    assert cart.load_from_file(f) == 4
    assert cart.items == {Product("Чай", 200): 3}

def test_load_sums_duplication(tmp_path):
    f = tmp_path / "dups.json"
    write_json(f, [
        {"name": "Молоко", "price": 500, "quantity": 1},
        {"name": "Молоко", "price": 500, "quantity": 2},
    ])
    cart = Cart()
    assert cart.load_from_file(f) == 0
    assert cart.items == {Product("Молоко", 500): 3}

def test_add_product():
    cart = Cart()
    phone = Product("Телефон", 150000)

    cart.add_product(phone)

    assert len(cart) == 1

def test_get_total():
    cart = Cart()

    phone = Product("Телефон", 150000)
    milk = Product("Молоко", 500)

    cart.add_product(phone)
    cart.add_product(milk)
    cart.add_product(milk)

    assert cart.get_total() == 151000

def test_remove_product():

    cart = Cart()

    phone = Product("Телефон", 150000)
    milk = Product("Молоко", 500)

    cart.add_product(phone)
    cart.add_product(milk)
    cart.add_product(milk)

    cart.remove_product(milk)
    cart.remove_product(milk) 

    assert len(cart) == 1

    assert cart.get_total() == 150000

def test_save_and_load_cart(tmp_path):
    cart = Cart()
    cart.add_product(Product("Телефон", 150000))
    cart.add_product(Product("Молоко", 500))
    cart.add_product(Product("Молоко", 500))

    f = tmp_path / "cart.json"
    cart.save_to_file(f)

    new_cart = Cart()
    assert new_cart.is_empty() is True
    new_cart.load_from_file(f)
    assert new_cart.items == cart.items

def test_load_nonexistent_file(tmp_path):
    new_cart = Cart()
    with pytest.raises(FileNotFoundError):
        new_cart.load_from_file(tmp_path / "nonexistent.json")

def test_is_empty():
    cart = Cart()
    assert cart.is_empty() is True

    cart.add_product(Product("Молоко", 500))
    assert cart.is_empty() is False

def test_same_product_increments_quantity():
    cart = Cart()
    cart.add_product(Product("Молоко", 500))
    cart.add_product(Product("Молоко", 500))
    assert cart.items == {Product("Молоко", 500): 2}

def test_different_price_is_different_item():
    cart = Cart()
    cart.add_product(Product("Молоко", 500))
    cart.add_product(Product("Молоко", 600))
    assert len(cart) == 2

def test_remove_missing_product():
    cart = Cart()
    assert cart.remove_product(Product("Хлеб", 100)) is False

def test_clear_cart():
    cart = Cart()
    cart.add_product(Product("Молоко", 500))
    cart.clear_cart()
    assert cart.is_empty() is True
    assert len(cart) == 0
    assert cart.items == {}

def test_len_and_is_empty():
    cart = Cart()
    assert len(cart) == 0
    assert cart.is_empty() is True

    cart.add_product(Product("Молоко", 500))
    assert len(cart) == 1
    assert cart.is_empty() is False

def test_format_items():
    cart = Cart()
    cart.add_product(Product("Молоко", 500))
    cart.add_product(Product("Молоко", 500))
    assert cart.format_items() == ["Молоко - 500 тг x 2"]