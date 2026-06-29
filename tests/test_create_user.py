import allure
import pytest

from data import (
    USER_WITHOUT_EMAIL,
    USER_WITHOUT_PASSWORD,
    USER_WITHOUT_NAME,
    REQUIRED_FIELDS_MESSAGE,
    USER_ALREADY_EXISTS_MESSAGE,
)
from user import UserMethods


class TestCreateUser:

    @allure.title('Создание уникального пользователя')
    def test_create_unique_user(self, created_user):
        response = created_user

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание уже существующего пользователя')
    def test_create_existing_user(self, authorized_user):
        user_data, _ = authorized_user
        response = UserMethods.create_user(user_data)

        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == USER_ALREADY_EXISTS_MESSAGE

    @pytest.mark.parametrize(
        'user_data',
        [
            USER_WITHOUT_EMAIL,
            USER_WITHOUT_PASSWORD,
            USER_WITHOUT_NAME
        ]
    )
    @allure.title('Создание пользователя без обязательного поля')
    def test_create_user_without_required_field(self, user_data):
        response = UserMethods.create_user(user_data)

        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == REQUIRED_FIELDS_MESSAGE