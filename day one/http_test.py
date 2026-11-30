def server(method, path):
    if method == "GET" and path == "/products":
        return 200, ["Телефон", "Ноутбук", "Мышь"]

    elif method == "GET" and path == "/about":
        return 200, "Это мой первый сервер"
    
    elif method == "GET" and path == "/cart":
        return 200, ["Телефон"]

    elif method == "DELETE" and path == "/products":
        return 200, "Товар удален"

    elif method == "POST" and path == "/products":
        return 201, "Товар создан"
    
    else:
        return 404, "Страница не найдена"


status, response = server("GET", "/products")

print("Статус:", status)
print("Ответ сервера:", response)