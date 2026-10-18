products = []

def main():
    print("=== СПИСОК ПОКУПОК ===\n")
    print("1. Показать список")
    print("2. Добавить товар")
    print("3. Удалить товар")
    print("4. Найти товар")
    print("5. Очистить список")
    print("0. Выход")
    
while True:
    main()
    while True:
        try:
            user_input = int(input("Выберите операцию: "))
            if user_input < 0 or user_input > 5:
                print("Такой операции нет.")
            else:
                break
        except ValueError:
            print("Нужно ввести цифру!")

    def show_list():
        if len(products) == 0:
            print("Список покупок пуст.")
        else:
            print("=== МОИ ПОКУПКИ ===\n")
            for i, value in enumerate(products, start=1):
                print(f"{i}. {value['product']} - {value['quantity']}шт - {value['price']}₸")
            total = sum(value['quantity'] * value['price'] for value in products) 
            print(f"Общая стоимость:{total}")
        
    def add_product():
        name = input("Введите название товара: ").strip()
        try:
            quantity = int((input("Количество продукта: ")))
            price = int(input("Цена продукта: "))
        except ValueError:
            print("Нужно ввести цифру!")
            return 
        
        if name == "":
           print("Нельзя добавлять пустой товар!") 
           return
        
        for i in products:
            if name.lower() == i["product"].lower():
                print("Этот товар уже добавлен!")   
                return 
              
        products.append({'product':name, 'quantity': quantity, 'price': price})
        print(f"Товар {name} добавлен!")
            
    def delete_product():
        name = str(input("Какой товар удалить?: "))
        found = False
        for i in products:
            if name == i["product"]:
                products.remove(i)
                print(f"Вы удалили {name}")
                found = True
                break
            elif found == False:
                print("Товар не найден")

    def search_product():
        search = str(input("Введите название: ")).lower()
        found = False

        for i in products:
            if search in i["product"].lower():
                print(f"Найдено: {i["product"]}")
                found = True
                
        if not found:
            print("Товар не найден")

    def clear_list():
        desicion = str(input("Вы уверены?(да/нет): "))
        if desicion == "да":
            products.clear()
            print("Вы очистили список")
        else:
            print("Операция отменена")
    def exit_program():
        print("Вы вышли из программы")

    if user_input == 1:
        show_list()
    elif user_input == 2:
        add_product()
    elif user_input == 3:
        delete_product()
    elif user_input == 4:
        search_product()
    elif user_input == 5:
        clear_list()
    elif user_input == 0:
        exit_program()
        break