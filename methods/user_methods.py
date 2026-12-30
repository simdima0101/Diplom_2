import allure
import requests
from data import Urls


class UserMethods:

    @staticmethod
    @allure.step('Создать пользователя')
    def create(payload):
        return requests.post(Urls.REGISTER, json=payload)

    @staticmethod
    @allure.step('Залогинить пользователя')
    def login(payload):
        return requests.post(Urls.LOGIN, json=payload)

    @staticmethod
    @allure.step('Удалить пользователя')
    def delete(token):
        return requests.delete(Urls.USER, headers={"Authorization": token})
