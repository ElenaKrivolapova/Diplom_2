import allure

from order import create_order


class TestCreateOrder:

    def test_create_order_authorized_user(self, authorized_user, ingredients):
        _, token = authorized_user
        response = create_order(ingredients, token)

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_authorization(
            self,
            ingredients
    ):
        response = create_order(
            ingredients
        )

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients(self):
        response = create_order([])

        assert response.status_code == 400
        assert response.json()['success'] is False

    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_ingredient_hash(self):
        response = create_order(
        ['invalid_hash']
        )

        assert response.status_code == 400
        assert response.json()['success'] is False