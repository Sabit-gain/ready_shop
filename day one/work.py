name = str(input("Ваше имя: "))
massive = []
for i in range(5):
    grade = int(input("Напишите оценки: "))
    massive.append(grade)
print(massive)
result = (sum(massive) / len(massive))
print(result)
if result == 5:
    print("Отлично", name)
elif result >= 4:
    print("Хорошо", name)
elif result >= 3:
    print("Удовлетворительно", name)
else:
    print("Нужно подтянуть знания", name)
print("Макс. оценка:", max(massive))
print("Мин. оценка:", min(massive))