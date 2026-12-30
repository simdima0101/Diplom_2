import allure
import requests
from data import Urls


class OrderMethods:

    @staticmethod
    @allure.step('Получить список ингредиентов')
    def get_ingredients():
        return requests.get(Urls.INGREDIENTS)

    @staticmethod
    @allure.step('Создать заказ с авторизацией')
    def create_with_auth(ingredients, token):
        return requests.post(
            Urls.ORDERS,
            json={"ingredients": ingredients},
            headers={"Authorization": token}
        )

    @staticmethod
    @allure.step('Создать заказ без авторизации')
    def create_without_auth(ingredients):
        return requests.post(Urls.ORDERS, json={"ingredients": ingredients})
