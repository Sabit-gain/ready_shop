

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
# print(f"Кол-во продукта: {quantity}")