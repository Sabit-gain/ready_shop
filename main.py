from projects.ready_shop.product import Product

from projects.ready_shop.cart import Cart

phone = Product("Телефон", 150000)  
milk = Product("Молоко ", 500)

cart = Cart()
cart.add_product(phone)
cart.add_product(milk)
cart.add_product(milk)


cart.save_to_file("cart_data.json")

new_cart = Cart()
new_cart.load_from_file("cart_data.json")

print("Товары в корзине:")
for line in new_cart.format_items():
    print(line)
print("Итого:", new_cart.get_total(), "тг")