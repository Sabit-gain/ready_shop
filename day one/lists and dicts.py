# students = [
#     {"name": "Али", "age": 16},
#     {"name": "Маша", "age": 17},
#     {"name": "Иван", "age": 15}
# ]
# print(students[0]["name"])
# print(students[1]["age"])
# print(students[2]["name"])


# products = [
#     {"name": "Молоко", "price": 450},
#     {"name": "Хлеб", "price": 300},
#     {"name": "Сыр", "price": 1200}
# ]

# for i in products:
#     print(i["name"], '-', i["price"])


# products = [
#     {"name": "Молоко", "price": 450},
#     {"name": "Хлеб", "price": 300},
#     {"name": "Сыр", "price": 1200},
#     {"name": "Масло", "price": 800}
# ]

# for i in products:
#     if i["price"] > 500:
#         print(i["name"], '-', i["price"])


# total = 0
# products = [
#     {"name": "Молоко", "price": 450, "quantity": 2},
#     {"name": "Хлеб", "price": 300, "quantity": 3},
#     {"name": "Сыр", "price": 1200, "quantity": 1}
# ]

# for i in products:
#     total += i["price"] * i["quantity"]
# print(total)


# users = [
#     {
#         "name": "Алекс",
#         "age": 16,
#         "city": "Караганда"
#     },
#     {
#         "name": "Маша",
#         "age": 17,
#         "city": "Алматы"
#     }
# ]

# for i in users:
#     if i["age"] >= 17:
#         print(i["name"], '-', i["city"])


# users = [
#     {"name": "Алекс", "age": 16},
#     {"name": "Маша", "age": 17}
# ]
# name = input("Введите имя: ")
# age = int(input("Введите возраст: "))
# users.append({"name":name, "age":age})
# for i in users:
#     print(i["name"])


users = [
    {"name": "Алекс", "age": 16},
    {"name": "Маша", "age": 17},
    {"name": "Иван", "age": 18}
]
name = input("Введите имя: ")
found = False
for i in users:
    if name in i["name"]:
        print(i["age"])
        found = True
        
if not found:
    print("Пользователь не найден.")