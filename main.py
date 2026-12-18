from cart import Cart
from product import Product

FILENAME = "cart_data.json"

CATALOG = [
    Product("Телефон", 150000),
    Product("Молоко", 500),
    Product("Хлеб", 150),
]

MENU = """
1 - Добавить товар
2 - Показать корзину
3 - Удалить товар
4 - Сохранить корзину
5 - Загрузить корзину
6 - Очистить корзину
0 - Выйти
"""


def parse_choice(raw, size):
    raw = raw.strip()
    if raw.isdigit() and 1 <= int(raw) <= size:
        return int(raw) -1
    return None

def choose_product():
    for i, p in enumerate(CATALOG, start=1):
        print(f"{i}. {p.name} - ({p.price}) тг")
    index = parse_choice(input("Номер товара: "), len(CATALOG))
    if index is None:
        print("Нет такого товара")
        return None
    return CATALOG[index]

def show_cart(cart):
    if cart.is_empty():
        print("Корзина пуста.")
        return
    print("Товары в корзине:")
    for line in cart.format_items():
        print(line)
    print("Итого:", cart.get_total(), "тг")

def main():
    cart = Cart()
    while True:
        print(MENU)
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            product = choose_product()
            if product:
                cart.add_product(product)
                print(f"{product.name} добавлен")
        elif choice == "2":
            show_cart(cart)
        elif choice == "3":
            product = choose_product()
            if product:
                cart.remove_product(product)
                print(f"{product.name} удален")
            else:
                print("Не найден в корзине")
        elif choice == "4":
            cart.save_to_file(FILENAME)
            print("Корзина сохранена")
        elif choice == "5":
            try:
                cart.load_from_file(FILENAME)
                print("Корзина загружена")
            except FileNotFoundError:
                print("Файл не найден")
        elif choice == "6":
            cart.clear_cart()
            print("Корзина очищена")
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()