class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"Товар: {self.name}, Цена: {self.price}"

    def __repr__(self):
        return f"Product('{self.name}', {self.price})"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented

        return self.name == other.name and self.price == other.price
    
    @staticmethod
    def is_valid_price(price):
        if price > 0:
            return True
        else:
            return False

    category = "Товары"

    @classmethod
    def show_category(cls):
        print(cls.category)

    @classmethod
    def change_category(cls, new_category):
        cls.category = new_category