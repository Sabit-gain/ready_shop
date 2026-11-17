import json

class Cart:
    def __init__(self):
        self.items = {}

    def add_product(self, product):
        key = (product.name, product.price)

        if key in self.items:
            self.items[key] += 1
        else:
            self.items[key] = 1

    def show_products(self):
        print("Товары в корзине:")

        for (name, price), quantity in self.items.items():
            print(f"{name} — {price} тг × {quantity}")

    def get_total(self):
        total = 0

        for (name, price), quantity in self.items.items():
            total += price * quantity

        return total

    def remove_product(self, product):
        key = (product.name, product.price)

        if key in self.items:
            if self.items[key] > 1:
                self.items[key] -= 1
                print(f"Количество {product.name} уменьшено на 1.")
            else:
                del self.items[key]
                print(f"{product.name} удалён из корзины.")
        else:
            print(f"{product.name} не найден в корзине.")

    def __len__(self):
        return sum(self.items.values())

    def is_empty(self):
        if len(self.items) == 0:
            return not self.items

    def clear_cart(self):
        self.items.clear()
        print("Корзина очищена!")

    def save_to_file(self, filename):
        data = []

        for (name, price), quantity in self.items.items():
            data.append({
                "name": name,
                "price": price,
                "quantity": quantity
            })

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def load_from_file(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.items.clear()

            for item in data:
                price = item.get("price")
                quantity = item.get("quantity")

                name = item.get("name")

                if not isinstance(name, str) or not name.strip():
                    print("Некорректные данные товара!")
                    continue
            
                if (

                    not isinstance(price, (int, float))
                    or isinstance(price, bool)
                    or not isinstance(quantity, int)
                    or isinstance(quantity, bool)
                    or price <= 0
                    or quantity <= 0
                ):
                    print("Некорректные данные товара!")
                    continue
                
                key = (item.get("name"), price)
                self.items[key] = quantity  

        except FileNotFoundError:
            print("Файл корзины не найден!")