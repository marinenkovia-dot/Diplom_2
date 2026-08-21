import allure
from api.user_api import UserApi
from api.data import ErrorMessages as EM

@allure.title('Тесты на вход пользователя')
class TestLogin:

    @allure.title('Проверка успешного входа пользователя')
    def test_login_existing_user(self, user):
        response = UserApi.login({
            "email": user["email"],
            "password": user["password"]
        })

        assert response.status_code == 200
        data = response.json()
        assert data.get("success") is True

    @allure.title('Проверка входа с неверным паролем')
    def test_login_invalid_pass(self, user):
        response = UserApi.login({
            "email": user["email"],
            "password": "incorrectpassword123"
        })

        assert response.status_code == 401
        data = response.json()
        assert data.get("message") == EM.USER_LOGIN_INCORRECT

    @allure.title('Проверка входа с неверным Email')
    def test_login_invalid_email(self, user):
        response = UserApi.login({
            "email": 'incorrectemail@yandex.ru',
            "password": user['password']
        })

        assert response.status_code == 401
        data = response.json()
        assert data.get("message") == EM.USER_LOGIN_INCORRECT

    @allure.title('Проверка входа без email')
    def test_login_invalid_without_email(self, user):
        response = UserApi.login({
            "password": user['password']
        })

        assert response.status_code == 401
        data = response.json()
        assert data.get("message") == EM.USER_LOGIN_INCORRECT

    @allure.title('Проверка входа без пароля')
    def test_login_invalid_without_pass(self, user):
        response = UserApi.login({
            "email": user["email"]
        })

        assert response.status_code == 401
        data = response.json()
        assert data.get("message") == EM.USER_LOGIN_INCORRECT