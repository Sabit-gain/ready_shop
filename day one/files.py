# name = input("Имя: ")
# with open("names.txt", "w", encoding="utf-8") as file:
#     file.write(f"Привет, {name}! Продолжаем изучать Python!")
# with open("names.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# print(content)


# task = input("Что нужно сделать?")
# with open("tasks.txt", "a", encoding="utf-8") as file:
#     file.write(task + "\n")
# with open("tasks.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# print(content)


# task = input("Что нужно сделать?")
# with open("tasks.txt", "a", encoding="utf-8") as file:
#     file.write(task + "\n")
# with open("tasks.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         print(line.strip())


# try:
#     with open("missing.txt", "r", encoding="utf-8") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("Файл не найден.")


# import json

# from console_store import products

# with open("products.json", "w", encoding="utf-8") as file:
#     json.dump(products, file, ensure_ascii=False, indent=4)
# with open("products.json", "r", encoding="utf-8") as file:
#     products = json.load(file)
# print(products)

