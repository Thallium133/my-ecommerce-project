# Лабораторная работа №3. Модульные тесты. CI. GitHub Actions (Python)

## Цель
Изучить принципы непрерывной интеграции (CI) и приобрести практические навыки автоматизации тестирования программного обеспечения в экосистеме GitHub посредством инструмента GitHub Actions.

## Ссылка на код
https://github.com/Thallium133/my-ecommerce-project

## Стек и окружение
- Python 3.9 / 3.11
- pytest 8.4.2
- coverage 7.10.7
- GitHub Actions (CI)

## Структура проекта
- `src/product.py` — класс `Product` (id, name, price, stock) с валидацией.
- `src/shopping_cart.py` — класс `ShoppingCart` (корзина, словарь `ID_товара: количество`).
- `tests/test_product.py` — тесты класса `Product`.
- `tests/test_shopping_cart.py` — тесты класса `ShoppingCart`.
- `.github/workflows/ci.yml` — CI-пайплайн GitHub Actions.
- `requirements.txt` — зависимости.
- `.gitignore`, `README.md`.

## Задание 1. Классы Product и ShoppingCart
- `Product`:
  - `id` — уникальный текстовый идентификатор (например, `"prod_102"`);
  - `name` — название товара;
  - `price` — стоимость единицы;
  - `stock` — доступное количество на складе.
  - Валидация: цена и остаток не могут быть отрицательными; `id` и `name` не могут быть пустыми — иначе `ValueError`.

- `ShoppingCart`:
  - хранит выбранные товары как `{"ID_товара": количество}`;
  - `add_product(product_id, quantity)` — запрещено `quantity <= 0`, запрещено превышать остаток на складе; при повторном добавлении количество увеличивается; при некорректных данных — `ValueError` / `KeyError`;
  - `remove_product(product_id, quantity)` — уменьшение количества или полное удаление. Если `quantity == текущему количеству` — товар удаляется полностью (возвращает `True`), иначе количество уменьшается (возвращает `False`); при ошибках — исключения;
  - `calculate_total(promo_code=None)` — расчёт стоимости корзины; поддержка промокодов `SALE10` (10%), `SALE20` (20%), `VIP30` (30%); при неизвестном промокоде — `ValueError`.

## Задание 2. Модульные тесты и coverage
- Модульные тесты написаны на `pytest`:
  - `test_product.py` — успешное создание товара и все ошибочные сценарии;
  - `test_shopping_cart.py` — добавление, увеличение количества, превышение склада, частичное/полное удаление, расчёт суммы без промокода, с промокодами и с неизвестным промокодом.
- Всего 15 тестов, все проходят (`15 passed`).
- Подключена библиотека `coverage`.
- В CI добавлен шаг проверки покрытия:
  ```bash
  coverage run -m pytest -v
  coverage report -m --fail-under=80