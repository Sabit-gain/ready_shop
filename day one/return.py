# def multiply(a,b):
#     return a*b
# multiply(5,6)


# def is_even(number):
#     if number % 2 == 0:
#         return True
#     else:
#         return False
# result = is_even(8)
# print(result)

# def get_max(a, b):
#     if a > b:
#         return a
#     else:
#         return b
# result = get_max(2, 6)
# print(result)
    

# def get_grade(score):
#     if score >= 90:
#         return "Отлично"
#     elif score >= 75:
#         return "Хорошо"
#     elif score >= 60:
#         return "Удовлетворительно"
#     else:
#         return "Неудовлетворительно"
# result = get_grade(67)
# print(result)


# def calculate_discount(price, percent):
#     pricepercent = price * percent / 100
#     newprice= price - pricepercent
#     return newprice

# result = calculate_discount(1000, 20)
# print(result)
    


# def power(number, degree=2):
#     return number ** degree
# print(power(5))
# print(power(2, 3))


# def calculate_total(price, quantity, discount=0):
#     no_discount = price * quantity
#     percent = no_discount * discount / 100
#     new_price = no_discount - percent
#     return new_price
# print(calculate_total(500, 2, 10)) 


# def calculate_stats(a, b):  
#     return a + b, a - b, a * b
# print(calculate_stats(10,3))


numbers = [10, 20, 30, 40]

def calculate_average(numbers):
    return sum(numbers) / len(numbers)
print(calculate_average(numbers))