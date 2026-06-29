import allure
import requests

from urls import INGREDIENTS, ORDERS


class OrderMethods:

    @staticmethod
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

    @staticmethod
    @allure.step('Получить список ингредиентов')
    def get_ingredients():
        return requests.get(INGREDIENTS)

    @staticmethod
    @allure.step('Получить заказы пользователя')
    def get_user_orders(token):
        return requests.get(
            ORDERS,
            headers={
                'Authorization': token
            }
        )
