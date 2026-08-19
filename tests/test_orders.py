import allure
from api.order_api import OrderApi
from api.data import ErrorMessages as EM


@allure.title('Тесты на создание заказа')
class TestOrders:

    @allure.title('Проверка создания заказа с авторизацией')
    def test_create_order_with_auth(self, user, ingredient_ids):
        response = OrderApi.create_order({
            "ingredients": ingredient_ids
        }, token=user["token"])

        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title('Проверка создания заказа без авторизации')
    def test_create_order_without_auth(self, ingredient_ids):
        response = OrderApi.create_order({
            "ingredients": ingredient_ids
        })

        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title('Проверка создания заказа с ингредиентами')
    def test_create_order_with_ingredients(self, user, ingredient_ids):
        response = OrderApi.create_order({
            "ingredients": ingredient_ids
        }, token=user["token"])

        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title('Проверка создания заказа без ингредиентов')
    def test_create_order_without_ingredients(self, user):
        response = OrderApi.create_order({
            "ingredients": []
        }, token=user["token"])

        assert response.status_code == 400
        assert response.json().get("message") == EM.ORDER_NO_INGREDIENTS 

    @allure.title('Проверка создания заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_hash(self, user):
        response = OrderApi.create_order({
            "ingredients": ["000000000000000000000000"]
        }, token=user["token"])

        assert response.status_code == 500, response.json().get("message")
