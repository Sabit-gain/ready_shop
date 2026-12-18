# Python Console Shop

Консольный магазин на Python.

## Возможности

- Добавление товаров в корзину
- Удаление товаров
- Подсчёт общей стоимости
- Сохранение корзины в JSON
- Загрузка корзины из JSON
- Проверка данных при загрузке
- Автоматические тесты с pytest

## Структура проекта

- `main.py` — запуск программы
- `product.py` — класс Product
- `cart.py` — класс Cart
- `test_cart.py` — автоматические тесты

## Установка

```bash
git clone https://github.com/Sabit-gain/ready_shop.git
cd ready_shop
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```
В Linux и MacOS активация: `source .venv/bin/activate`.

## Запуск

```bash
python main.py
```
Пример:

```
1 - Добавить товар :
1. Телефон - (150000) тг
2. Молоко - (500) тг
3. Хлеб - (150) тг
```

## Запуск тестов

```bash
python -m pytest -v
python -m ruff check .
```
## Планы

- Превратить корзину в веб-API на FastAPI
- Хранить данные в SQLite
- Сделать веб-интерфейс