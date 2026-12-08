class Product:
    def __init__(self, name, price):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название не может быть пустым")
        if not self.is_valid_price(price):
            raise ValueError("Цена должна быть положительным числом")
        self.name = name.strip()
        self.price = price
    
    @staticmethod
    def is_valid_price(price):
        return (
            isinstance(price, (int, float))
            and not isinstance(price, bool)
            and price > 0
        )

    category = "Товары"

    @classmethod
    def show_category(cls):
        print(cls.category)

    @classmethod
    def change_category(cls, new_category):
        cls.category = new_category