# products = [
#     {"name": "Молоко", "price": 450},
#     {"name": "Хлеб", "price": 300},
#     {"name": "Сыр", "price": 1200},
#     {"name": "Масло", "price": 800}
# ]

# def find_products(products, max_price):
#     new_products = []
#     for i in products:
#         if i["price"] <= max_price:
#             new_products.append(i)
#     return new_products
# result = find_products(products, 500)
# print(result)
        

# products = [
#     {"name": "Молоко", "price": 450},
#     {"name": "Хлеб", "price": 300},
#     {"name": "Сыр", "price": 1200},
#     {"name": "Масло", "price": 800}
# ]

# def count_expensive(products, min_price):
#     count = 0 
#     for i in products:
#         if i["price"] > min_price:
#             count += 1
#     return count
# result = count_expensive(products, 500)
# print(result)


# products = [
#     {"name": "Молоко", "price": 450},
#     {"name": "Хлеб", "price": 300},
#     {"name": "Сыр", "price": 1200},
#     {"name": "Масло", "price": 800}
# ]

# def search_products(products, query):
#     new_list = []
#     for i in products:
#         if query.lower() in i["name"].lower():
#             new_list.append(i)
#     return new_list
# result = search_products(products, "мол")
# print(result)


# products = [
#     {"name": "Молоко", "price": 450, "quantity": 2},
#     {"name": "Хлеб", "price": 300, "quantity": 3},
#     {"name": "Сыр", "price": 1200, "quantity": 1}
# ]

# def calculate_total(products):
#     total = 0
#     for i in products:
#         total += (i["price"] * i["quantity"])
#     return total
# result = calculate_total(products)
# print(result)


# products = [
#     {"name": "Молоко", "category": "Еда", "price": 450},
#     {"name": "Мыло", "category": "Гигиена", "price": 200},
#     {"name": "Хлеб", "category": "Еда", "price": 300},
#     {"name": "Шампунь", "category": "Гигиена", "price": 700}
# ]

# def filter_by_category(products, category):
#     new_list = []
#     for i in products:
#         if i["category"] == category:
#             new_list.append(i)
#     return new_list
# result = filter_by_category(products, "Еда")
# print(result)


# products = [
#     {"name": "Молоко", "price": 450},
#     {"name": "Хлеб", "price": 300},
#     {"name": "Сыр", "price": 1200},
#     {"name": "Масло", "price": 800}
# ]

# def find_most_expensive(products):
#     most_expensive = products[0]
#     for i in products:
#         if i["price"] > most_expensive["price"]:
#             most_expensive = i
#     return most_expensive
# result = find_most_expensive(products)
# print(result)


# products = [
#     {"name": "Молоко", "category": "Еда", "price": 450},
#     {"name": "Мыло", "category": "Гигиена", "price": 200},
#     {"name": "Хлеб", "category": "Еда", "price": 300},
#     {"name": "Шампунь", "category": "Гигиена", "price": 700},
#     {"name": "Сыр", "category": "Еда", "price": 1200}
# ]

# def count_by_category(products, category):
#     count = 0 
#     for i in products:
#         if i["category"] == category:
#             count += 1
#     return count
# result = count_by_category(products, "Еда")
# print(result)


# products = [
#     {"name": "Молоко", "price": 400},
#     {"name": "Хлеб", "price": 200},
#     {"name": "Сыр", "price": 1000},
#     {"name": "Масло", "price": 400}
# ]

# def find_above_average(products):
#     new_list = []
#     total = 0
#     for i in products:
#         total += i["price"]
#     average = total / len(products)
#     for i in products:
#         if i["price"] > average:
#             new_list.append(i)
#     return new_list
# result = find_above_average(products)
# print(result)


# products = [
#     {"name": "Молоко", "category": "Еда", "price": 450, "quantity": 2},
#     {"name": "Мыло", "category": "Гигиена", "price": 200, "quantity": 3},
#     {"name": "Хлеб", "category": "Еда", "price": 300, "quantity": 4},
#     {"name": "Шампунь", "category": "Гигиена", "price": 700, "quantity": 1}
# ]

# def get_total_by_category(products, category):
#     total = 0
#     for i in products:
#         if i["category"] == category:
#             total += (i["price"] * i["quantity"])
#     return total
# result = get_total_by_category(products, "Еда")
# print(result)


products = [
    {"name": "Молоко", "price": 450, "quantity": 2},
    {"name": "Хлеб", "price": 300, "quantity": 3},
    {"name": "Сыр", "price": 1200, "quantity": 1}
]

def get_cart_summary(products):
    total_items = 0
    total_price = 0
    for i in products:
        total_items += i["quantity"]
        total_price += (i["price"] * i["quantity"])
    return {"total_items": total_items,"total_price": total_price}
result = get_cart_summary(products)
print(result)