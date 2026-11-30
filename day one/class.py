# class Product:
#     def __init__(self, name, price, stock):
#         self.name = name
#         self.price = price
#         self.stock = stock

# def add_stock(self, amount):
#     if amount > 0:
#         self.stock += amount
#     else:
#         print("Количество должно быть больше нуля!")


# def remove_stock(self, amount):
#         if amount <= 0:
#             print("Количество должно быть больше нуля!")
#         elif amount > self.stock:
#              print("Недостаточно товара на складе!")
#         else:
#             self.stock -= amount

# def sell(self, amount):
#     if amount <= 0:
#         print("Количество должно быть больше нуля!")
#     elif amount > self.stock:
#         print("Недостаточно товара на складе!")
#     else:
#         self.stock -= amount
#         print("Продажа успешна!")


# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def show_info(self):
#         print(f"Товар: {self.name}")
#         print(f"Цена: {self.price}")

#     def change_price(self, new_price):
#         if new_price > 0:
#             self.price = new_price
#         else:
#             print("Цена должна быть больше нуля!")

# phone = Product("Телефон", 150000)
# headphones = Product("Наушники", 12000)

# phone.show_info()
# headphones.show_info()


# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def show_info(self):
#         print(f"Товар: {self.name}")
#         print(f"Цена: {self.price}")

#     def discount(self, percent):
#         self.price = self.price * (1 - percent / 100)
#         print(f"Цена со скидкой: {self.price}")

# phone = Product("Телефон", 150000)
# phone.discount(10)
# phone.show_info()

# class FoodProduct(Product):
#     def __init__(self, name, price, expiry_date):
#         super().__init__(name, price)
#         self.expiry_date = expiry_date

#     def show_info(self):
#         print(f"Товар: {self.name}")
#         print(f"Цена: {self.price}")
#         print(f"Срок годности: {self.expiry_date}")

# milk = FoodProduct("Молоко", 500, "7 дней")
# milk.show_info()


# class DrinkProduct(Product):
#     def __init__(self, name, price, volume):
#         super().__init__(name, price)
#         self.volume = volume

#     def show_info(self):
#         print(f"Товар: {self.name}")
#         print(f"Цена: {self.price}")
#         print(f"Объем: {self.volume} мл")

# water = DrinkProduct("Вода", 300, 1000)
# water.show_info()


# products = [
#     FoodProduct("Молоко", 500, "7 дней"),
#     DrinkProduct("Вода", 300, 1000),
#     Product("Телефон", 150000)
# ]

# for product in products:
#     product.show_info()
#     print("---")


# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self._price = price

#     @property
#     def price(self):
#         return self._price

#     @price.setter
#     def price(self, new_price):
#         if new_price > 0:
#             self._price = new_price
#         else:
#             raise ValueError("Цена должна быть больше нуля!")

#     def change_price(self, new_price):
#         if new_price > 0:
#             self._price = new_price
#         else:
#             print("Цена должна быть больше нуля!")

#     def show_info(self):
#         print(f"Товар: {self.name}")
#         print(f"Цена: {self.price}")

# phone = Product("Телефон", 150000)
# try:
#     change_price = 140000
#     change_price = -500    
# except ValueError:
#     print("Ошибка: Цена должна быть больше нуля!")

# phone.show_info()