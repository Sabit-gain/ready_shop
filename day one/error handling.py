# while True:
#     try:
#         age = int(input("Введите возраст: "))
#         if age < 0 or age > 120:
#             print("Некорректный возраст!.")
#         else:
#             print(f"Ваш возраст: {age}")
#             break
#     except ValueError:
#         print("Введите возраст числом!.")


# def get_price():
#     while True:
#         try:
#             price = float(input("Введите цену товара: "))
#             if price <= 0:
#                 print("Цена должна быть больше нуля!")
#             else:
#                 return price
#         except ValueError:
#             print("Введите цену числом!")
    
# get_price()


def get_quantity():
    while True:
        try:
            quantity = int(input("Введите кол-во товара: "))
            if quantity <= 0:
                print("Количество должно быть больше нуля!")
            else:
                return quantity
        except ValueError:
            print("Введите целое число!")
quantity = get_quantity()
print(f"Кол-во продукта: {quantity}")