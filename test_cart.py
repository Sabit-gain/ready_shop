from cart import Cart
from product import Product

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

def test_save_and_load_cart():
    cart = Cart()

    phone = Product("Телефон", 150000)

    cart.add_product(phone)

    cart.save_to_file("test_cart.json")

    new_cart = Cart()
    new_cart.load_from_file("test_cart.json")

    assert len(new_cart) == 1
    assert new_cart.get_total() == 150000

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

def test_remove_missing_product(capsys):
    cart = Cart()
    cart.remove_product(Product("Хлеб", 100))
    assert "не найден" in capsys.readouterr().out

def test_clear_cart(capsys):
    cart = Cart()
    cart.add_product(Product("Молоко", 500))
    cart.clear_cart()
    assert cart.is_empty() is True
    assert "Корзина очищена!" in capsys.readouterr().out

def test_len_and_is_empty():
    cart = Cart()
    assert len(cart) == 0
    assert cart.is_empty() is True

    cart.add_product(Product("Молоко", 500))
    assert len(cart) == 1
    assert cart.is_empty() is False