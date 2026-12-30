import allure
import pytest
from data import Messages
from methods.user_methods import UserMethods


class TestCreateUser:

    @allure.title('Можно создать уникального пользователя')
    def test_create_unique_user(self, user_data):
        response = UserMethods.create(user_data)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"] == {
            "email": user_data["email"],
            "name": user_data["name"]
        }

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован')
    def test_create_existing_user(self, user):
        response = UserMethods.create(user)

        assert response.status_code == 403
        assert response.json()["message"] == Messages.USER_EXISTS

    @allure.title('Нельзя создать пользователя без поля {missing_field}')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_without_required_field(self, user_data, missing_field):
        payload = user_data.copy()
        del payload[missing_field]

        response = UserMethods.create(payload)

        assert response.status_code == 403
        assert response.json()["message"] == Messages.REQUIRED_FIELDS
