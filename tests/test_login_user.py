import allure
from data import Messages
from helpers import generate_user_data
from methods.user_methods import UserMethods


class TestLoginUser:

    @allure.title('Существующий пользователь может войти')
    def test_login_existing_user(self, user):
        response = UserMethods.login({
            "email": user["email"],
            "password": user["password"]
        })

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == user["email"]
        assert "accessToken" in response.json()

    @allure.title('Нельзя войти с неверным логином и паролем')
    def test_login_with_incorrect_credentials(self):
        # Данные сгенерированы, но пользователь с ними не создан
        payload = generate_user_data()

        response = UserMethods.login({
            "email": payload["email"],
            "password": payload["password"]
        })

        assert response.status_code == 401
        assert response.json()["message"] == Messages.INCORRECT_CREDENTIALS
