import allure
from data import INVALID_INGREDIENT_HASH, Messages
from methods.order_methods import OrderMethods


class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией и ингредиентами')
    def test_create_order_with_auth(self, token, ingredients):
        response = OrderMethods.create_with_auth(ingredients, token)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "number" in response.json()["order"]

        # В ответе должны быть те же ингредиенты, которые мы отправили
        order_ingredients = response.json()["order"]["ingredients"]
        assert [item["_id"] for item in order_ingredients] == ingredients

    @allure.title('Создание заказа без авторизации с ингредиентами')
    def test_create_order_without_auth(self, ingredients):
        response = OrderMethods.create_without_auth(ingredients)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "number" in response.json()["order"]

    @allure.title('Нельзя создать заказ без ингредиентов')
    def test_create_order_without_ingredients(self, token):
        response = OrderMethods.create_with_auth([], token)

        assert response.status_code == 400
        assert response.json()["message"] == Messages.NO_INGREDIENTS

    @allure.title('Нельзя создать заказ с неверным хешем ингредиентов')
    def test_create_order_with_invalid_hash(self, token):
        response = OrderMethods.create_with_auth([INVALID_INGREDIENT_HASH], token)

        assert response.status_code == 500
        # При этой ошибке сервер возвращает HTML, а не JSON, поэтому проверяем текст ответа
        assert Messages.SERVER_ERROR in response.text
