import allure

from order import create_order
from order import get_user_orders


class TestGetUserOrders:

    @allure.title('Получение заказов авторизованного пользователя')
    def test_get_orders_authorized_user(
        self,
        authorized_user,
        ingredients
    ):
        _, token = authorized_user
        create_order(ingredients, token)
        response = get_user_orders(token)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'orders' in response.json()

    @allure.title('Получение заказов неавторизованного пользователя')
    def test_get_orders_unauthorized_user(self):
        response = get_user_orders('')

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == 'You should be authorised'