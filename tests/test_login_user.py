import allure

from data import WRONG_LOGIN, WRONG_LOGIN_MESSAGE
from user import UserMethods


class TestLoginUser:

    @allure.title('Логин существующего пользователя')
    def test_login_existing_user(self, authorized_user):
        user_data, _ = authorized_user
        response = UserMethods.login_user(user_data)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'accessToken' in response.json()
        assert 'refreshToken' in response.json()

    @allure.title('Логин с неверным логином и паролем')
    def test_login_with_wrong_email_and_password(self):

        response = UserMethods.login_user(WRONG_LOGIN)

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == WRONG_LOGIN_MESSAGE