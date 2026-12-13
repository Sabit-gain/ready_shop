import json
from product import Product

class Cart:
    def __init__(self):
        self.items = {}

    def add_product(self, product):
        self.items[product] = self.items.get(product, 0) + 1

    def show_products(self):
        print("Товары в корзине:")

        for product, quantity in self.items.items():
            print(f"{product.name} — {product.price} тг × {quantity}")

    def get_total(self):
        return sum(p.price * q for p, q in self.items.items())

    
    def remove_product(self, product):
        if product in self.items:
            if self.items[product] > 1:
                self.items[product] -= 1
                print(f"Количество товара '{product.name}' уменьшено на 1.")
            else:
                del self.items[product]
                print(f"{product.name} удален из корзины.")
        else:
            print(f"{product.name} не найден в корзине.")

    def __len__(self):
        return sum(self.items.values())

    def is_empty(self):
        return not self.items

    def clear_cart(self):
        self.items.clear()
        print("Корзина очищена!")

    def save_to_file(self, filename):
        data = []

        for product, quantity in self.items.items():
            data.append({
                "name": product.name,
                "price": product.price,
                "quantity": quantity
            })

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def load_from_file(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            print("Файл корзины не найден!")
            return
        except json.JSONDecodeError:
            print("Файл повреждён!")
            return
    
        if not isinstance(data, list):
            print("Некорректный формат файла!")
            return
    
        new_items = {}
        for item in data:
            if not isinstance(item, dict):
                print("Некорректные данные товара!")
                continue
            
            quantity = item.get("quantity")
            if (
                not isinstance(quantity, int)
                or isinstance(quantity, bool)
                or quantity <= 0
            ):
                print("Некорректные данные товара!")
                continue
            
            try:
                product = Product(item.get("name"), item.get("price"))
            except ValueError:
                print("Некорректные данные товара!")
                continue
            
            new_items[product] = new_items.get(product, 0) + quantity
    
        self.items = new_items