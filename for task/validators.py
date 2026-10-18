def get_price(price):
    if price <= 0:
        raise ValueError("Не может быть равно нулю")
    return price
result = get_price(450)
print(result)

def get_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Не может быть равно нулю")
    return quantity
result = get_quantity(5)
print(result)


# def check_age(age):
#     if age < 0:
#         raise ValueError("Возраст не может быть отрицательным!")
#     return age

# try:
#     result = check_age(-3)
#     print(result)
# except ValueError as error:
#     print(error)
# print("Проверка завершена!")