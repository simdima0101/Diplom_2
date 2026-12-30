# Diplom_2

Автотесты API для сервиса Stellar Burgers.

Библиотеки: `pytest`, `requests`, `allure-pytest`.

## Что проверяется

- `tests/test_create_user.py` — создание пользователя
- `tests/test_login_user.py` — вход пользователя
- `tests/test_create_order.py` — создание заказа

## Структура

- `data.py` — адреса эндпоинтов и тексты ошибок
- `helpers.py` — генерация данных пользователя
- `methods/` — запросы к API
- `conftest.py` — фикстуры

## Запуск

Установить зависимости:

    pip install -r requirements.txt

Запустить тесты и собрать данные для отчёта:

    pytest tests --alluredir=allure_results

Открыть отчёт Allure:

    allure serve allure_results
