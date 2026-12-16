import json

from product import Product


class Cart:
    def __init__(self):
        self.items = {}

    def add_product(self, product):
        self.items[product] = self.items.get(product, 0) + 1

    def format_items(self):
        return [
            f"{product.name} - {product.price} тг x {quantity}"
            for product, quantity in self.items.items()
        ]

    def get_total(self):
        return sum(p.price * q for p, q in self.items.items())

    
    def remove_product(self, product):
        if product not in self.items:
            return False
        if self.items[product] > 1:
            self.items[product] -= 1
        else:
            del self.items[product]
        return True

    def __len__(self):
        return sum(self.items.values())

    def is_empty(self):
        return not self.items

    def clear_cart(self):
        self.items.clear()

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
        with open(filename, "r", encoding="utf-8") as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError as e:
                raise ValueError("Файл поврежден") from e

        if not isinstance(data, list):
            raise ValueError("Некорректный формат файла")
    
        new_items = {}
        skipped = 0
        for item in data:

            quantity = item.get("quantity")
            if (
                not isinstance(quantity, int)
                or isinstance(quantity, bool)
                or quantity <= 0
            ):
                skipped += 1
                continue

            try:
                product = Product(item.get("name"), item.get("price"))
            except ValueError:
                skipped += 1
                continue

            new_items[product] = new_items.get(product, 0) + quantity
    
        self.items = new_items
        return skipped