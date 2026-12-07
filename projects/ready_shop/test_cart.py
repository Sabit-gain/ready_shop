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