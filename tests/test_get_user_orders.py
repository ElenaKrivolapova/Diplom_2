import allure

from data import UNAUTHORIZED_MESSAGE
from order import OrderMethods


class TestGetUserOrders:

    @allure.title('Получение заказов авторизованного пользователя')
    def test_get_orders_authorized_user(
        self,
        authorized_user,
        ingredients
    ):
        _, token = authorized_user
        OrderMethods.create_order(ingredients, token)
        response = OrderMethods.get_user_orders(token)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'orders' in response.json()

    @allure.title('Получение заказов неавторизованного пользователя')
    def test_get_orders_unauthorized_user(self):
        response = OrderMethods.get_user_orders('')

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == UNAUTHORIZED_MESSAGE