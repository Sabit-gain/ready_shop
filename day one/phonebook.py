# phonebook = {}
# for i in range(3):
#     name = str(input("Введите имя: "))
#     number = str(input("Введите номер телефона: "))
#     phonebook[name] = number

# search = str(input("Кого хотите найти?: "))
# if search in phonebook:
#     print(phonebook[search])
# else:
#     print("Контакт не найден")

phonebook = {}
for i in range(5):
    name = str(input("Введите имя: ")).lower()
    number = str(input("Введите номер телефона: "))
    phonebook[name] = number
unique_numbers = set(phonebook.values())
print("Уникальных номеров:", len(unique_numbers))

search = str(input("Кого найти?: ")).lower()
if search in phonebook:
    print("Телефон:", phonebook[search])
else:
    print("Контакт не найден")