from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    name: str
    price: float

    category = "Товары"

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Название не может быть пустым")
        if not self.is_valid_price(self.price):
            raise ValueError("Цена должна быть положительным числом")
        object.__setattr__(self, "name", self.name.strip())

    def __str__(self):
        return f"Товар: {self.name}, Цена: {self.price}"

    @staticmethod
    def is_valid_price(price):
        return (
            isinstance(price, (int, float))
            and not isinstance(price, bool)
            and price > 0
        )

    @classmethod
    def show_category(cls):
        print(cls.category)

    @classmethod
    def change_category(cls, new_category):
        cls.category = new_category