# text = "  Привет, Python!  ".strip()
# print(text.lower())


# text = "Я изучаю Python и хочу стать backend-разработчиком".lower()

# if "python" in text:
#     print("Python найден!")
# else:
#     print("Python не найден.")


# numbers = [10, 25, 7, 42, 18]
# numbers.append(30)
# numbers.remove(7)
# print(numbers)


# names = ["Алекс", "Иван", "Алексей", "Мария", "Ирина"]

# for i in names:
#     if "алекс" in i.lower():
#         print(i)


# numbers = [5, 12, 8, 21, 3, 16, 10]
# for i in numbers:
#     if i > 10:
#         print(i)


# numbers = [4, 7, 10, 3, 8, 15]
# even_numbers = []

# for i in numbers:
#     if i % 2 == 0:
#         even_numbers.append(i)

# print(even_numbers)


# names = ["  Алекс  ", "ИВАН", "  Мария", "ПЕТР  "]
# clean_names = []
# for i in names:
#     i = i.strip()
#     clean_names.append(i.lower())
# print(clean_names)


products = ["Молоко", "Хлеб", "Молоко", "Сыр", "Хлеб", "Масло"]
unique_products = []
for i in products:
    if i not in unique_products:
        unique_products.append(i)
print(unique_products)