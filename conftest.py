import pytest
from helpers import generate_user_data
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods


@pytest.fixture
def user_data():
    payload = generate_user_data()

    yield payload

    response = UserMethods.login(payload)
    token = response.json().get('accessToken')
    if token:
        UserMethods.delete(token)


@pytest.fixture
def user(user_data):
    UserMethods.create(user_data)
    return user_data


@pytest.fixture
def token(user):
    response = UserMethods.login(user)
    return response.json()['accessToken']


@pytest.fixture
def ingredients():
    response = OrderMethods.get_ingredients()
    all_ingredients = response.json()['data']
    return [all_ingredients[0]['_id'], all_ingredients[1]['_id']]
