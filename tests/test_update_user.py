import allure
import pytest

from user import UserMethods
from data import NEW_EMAIL, NEW_PASSWORD, NEW_NAME, UNAUTHORIZED_MESSAGE


class TestUpdateUser:

    @pytest.mark.parametrize(
        'data',
        [
            {'email': NEW_EMAIL},
            {'password': NEW_PASSWORD},
            {'name': NEW_NAME}
        ]
    )
    @allure.title('Изменение данных пользователя с авторизацией')
    def test_update_user_with_authorization(self, authorized_user, data):
        _, token = authorized_user
        response = UserMethods.update_user(token, data)

        assert response.status_code == 200
        assert response.json()['success'] is True

    @pytest.mark.parametrize(
        'data',
        [
            {'email': 'new_email@mail.ru'},
            {'password': 'new_password123'},
            {'name': 'NewName'}
        ]
    )
    @allure.title('Изменение данных пользователя без авторизации')
    def test_update_user_without_authorization(self, data):

        response = UserMethods.update_user('', data)

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == UNAUTHORIZED_MESSAGE