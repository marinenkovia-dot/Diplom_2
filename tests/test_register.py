import allure
from api.user_api import UserApi
from api.data import ErrorMessages as EM


@allure.title('Тесты на регистрацию пользователя')
class TestRegister:

    @allure.title('Проверка успешной регистрации уникального пользователя')
    def test_register_unique_user(self, registered_user):
        assert registered_user.get("token") is not None

    @allure.title('Проверка невозможности регистрации двух одинаковых пользователей')
    def test_register_duplicate_user(self, registered_user):
        user_data = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "name": registered_user["name"]
        }
        response2 = UserApi.register(user_data)
        assert response2.status_code == 403
        assert response2.json().get("success") is False and EM.USER_REGISTER_EXISTS in response2.json().get("message")

    @allure.title('Проверка регистрации без обязательного поля name')
    def test_register_missing_name(self, user_data):
        response = UserApi.register({
            "email": user_data["email"],
            "password": user_data["password"]
        })

        assert response.status_code == 403
        data = response.json()
        assert data.get("success") is False and EM.USER_REGISTER_EMPTY_FIELD in data.get("message")

    @allure.title('Проверка регистрации без обязательного поля email')
    def test_register_missing_email(self, user_data):
        response = UserApi.register({
            "name": user_data["name"],
            "password": user_data["password"]
        })

        assert response.status_code == 403
        data = response.json()
        assert data.get("success") is False and EM.USER_REGISTER_EMPTY_FIELD in data.get("message")

    @allure.title('Проверка регистрации без обязательного поля password')
    def test_register_missing_pass(self, user_data):
        response = UserApi.register({
            "name": user_data["name"],
            "email": user_data["email"]
        })

        assert response.status_code == 403
        data = response.json()
        assert data.get("success") is False and EM.USER_REGISTER_EMPTY_FIELD in data.get("message")