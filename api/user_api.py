import requests
import allure
from api.data import Urls


class UserApi:

    @staticmethod
    @allure.step('Регистрация пользователя')
    def register(payload):
        url = f"{Urls.BASE_URL}{Urls.USER_REGISTER}"
        return requests.post(url, json=payload)

    @staticmethod
    @allure.step('Вход пользователя')
    def login(payload):
        url = f"{Urls.BASE_URL}{Urls.USER_LOGIN}"
        return requests.post(url, json=payload)

    @staticmethod
    @allure.step('Удаление пользователя')
    def delete_user(token):
        url = f"{Urls.BASE_URL}{Urls.USER_DELETE}"
        headers = {"Authorization": token}
        return requests.delete(url, headers=headers)
