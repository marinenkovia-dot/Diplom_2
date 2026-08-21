import requests
import allure
from api.data import Urls


class OrderApi:

    @staticmethod
    @allure.step('Создание заказа')
    def create_order(payload, token=None):
        url = f"{Urls.BASE_URL}{Urls.ORDER}"
        headers = {}
        if token:
            headers["Authorization"] = token
        return requests.post(url, json=payload, headers=headers)

    @staticmethod
    @allure.step('Получение ингредиентов')
    def get_ingredients():
        url = f"{Urls.BASE_URL}{Urls.INGREDIENTS}"
        return requests.get(url)
