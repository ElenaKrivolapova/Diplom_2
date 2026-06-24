import allure
import requests

from urls import REGISTER
from urls import LOGIN
from urls import USER


@allure.step('Создать пользователя')
def create_user(user_data):

    return requests.post(
        REGISTER,
        json=user_data
    )


@allure.step('Авторизовать пользователя')
def login_user(user_data):

    return requests.post(
        LOGIN,
        json=user_data
    )


@allure.step('Изменить данные пользователя')
def update_user(token, data):

    return requests.patch(
        USER,
        headers={
            'Authorization': token
        },
        json=data
    )


@allure.step('Удалить пользователя')
def delete_user(token):

    return requests.delete(
        USER,
        headers={
            'Authorization': token
        }
    )