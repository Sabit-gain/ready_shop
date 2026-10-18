products = [
    {"name": "Молоко", "price": 450, "quantity": 10},
    {"name": "Хлеб", "price": 300, "quantity": 15},
    {"name": "Сыр", "price": 1200, "quantity": 5},
    {"name": "Масло", "price": 800, "quantity": 7},
    {"name": "Яблоки", "price": 600, "quantity": 20}
]
cart = []


def show_products(products):
    print("=== Каталог товаров ===")
    for i in products:
        print(f"{i['name']} - {i['price']}тг. Остаток: {i['quantity']}шт.")
show_products(products)


def search_product(products, query):
    found_products = []
    for i in products:
        if query.lower() in i["name"].lower():
            found_products.append(i)
    return found_products


def filter_by_price(products, max_price):
    list_by_max = []
    for i in products:
        if i["price"] <= max_price:
            list_by_max.append(i)
    return list_by_max


def add_to_cart(products, cart):
    product_name = input("Введите название товара: ")
    for i in products:
        if product_name.lower() == i["name"].lower():
            cart.append(i)
            print("Товар добавлен в корзину.")
            return
    print("Товар не найден.")
        
        
def show_cart(cart):
    total = 0
    if len(cart) == 0:
        print("Список покупок пуст.")
    else:
        print("=== Ваша корзина ===")
        for i in cart:
            print(f"{i['name']} - {i['price']}тг. Остаток: {i['quantity']}шт.")
            total += i["quantity"] * i["price"]
    print(f"Общая стоимость:{total}")


def remove_from_cart(cart, product_name):
    for i in cart:
        if i["name"].lower() == product_name.lower():
            cart.remove(i)
            return "Товар удалён из корзины."
    else:
        return "Товар не найден в корзине."


while True:
    print("=== Консольный магазин ===")
    print("1. Показать товары")
    print("2. Найти товар")
    print("3. Показать корзину")
    print("4. Удалить товар из корзины")
    print("5. Добавить товар в корзину.")
    print("0. Выход")

    user_input = int(input("Выберите операцию: "))
    
    if user_input == 1:
        show_products(products)
    elif user_input == 2:
        query = input("Введите название товара: ")
        result = search_product(products, query)
        print(result)
    elif user_input == 3:
        show_cart(cart)
    elif user_input == 4:
        product_name = input("Введите название товара для удаления: ")
        remove_from_cart(cart, product_name)
    elif user_input == 5:
        add_to_cart(products, cart)
    elif user_input == 0:
        print("Программа завершена")
        break
    else:
        print("Неверный выбор.")