import pytest
from helpers import generate_user_data
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods


@pytest.fixture
def user_data():
    """Генерирует данные пользователя, но НЕ создаёт его.
    После теста удаляет пользователя, если тот был создан."""
    payload = generate_user_data()

    yield payload

    response = UserMethods.login(payload)
    token = response.json().get('accessToken')
    if token:
        UserMethods.delete(token)


@pytest.fixture
def user(user_data):
    """Создаёт пользователя до теста. Удаление берёт на себя user_data."""
    UserMethods.create(user_data)
    return user_data


@pytest.fixture
def token(user):
    """Логинит созданного пользователя и возвращает его токен."""
    response = UserMethods.login(user)
    return response.json()['accessToken']


@pytest.fixture
def ingredients():
    """Берёт из API хеши первых двух ингредиентов."""
    response = OrderMethods.get_ingredients()
    all_ingredients = response.json()['data']
    return [all_ingredients[0]['_id'], all_ingredients[1]['_id']]
