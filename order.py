import allure
import requests

from urls import ORDERS
from urls import INGREDIENTS


@allure.step('Создать заказ')
def create_order(ingredients, token=None):

    headers = {}

    if token:
        headers = {
            'Authorization': token
        }

    return requests.post(
        ORDERS,
        headers=headers,
        json={
            'ingredients': ingredients
        }
    )


@allure.step('Получить список ингредиентов')
def get_ingredients():

    return requests.get(INGREDIENTS)


@allure.step('Получить заказы пользователя')
def get_user_orders(token):

    return requests.get(
        ORDERS,
        headers={
            'Authorization': token
        }
    )