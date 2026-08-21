import random
import string
import pytest
from faker import Faker
from api.user_api import UserApi
from api.order_api import OrderApi


fake = Faker("ru_RU")


def _generate_user_data():
    """Генерирует уникальные данные для пользователя."""
    return {
        "email": f"test_{''.join(random.choice(string.ascii_lowercase) for _ in range(8))}@yandex.ru",
        "password": ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(12)),
        "name": fake.name()
    }


@pytest.fixture
def user():
    """Создаёт пользователя перед тестом и удаляет его после."""
    user_data = _generate_user_data()
    response = UserApi.register(user_data)
    user_data["token"] = response.json()["accessToken"]
    
    yield user_data

    UserApi.delete_user(user_data["token"])


@pytest.fixture
def user_data():
    """Генерирует данные пользователя без регистрации."""
    return _generate_user_data()


@pytest.fixture
def registered_user():
    """Регистрирует пользователя перед тестом и удаляет его после."""
    user_data = _generate_user_data()
    response = UserApi.register(user_data)
    user_data["token"] = response.json()["accessToken"]

    yield user_data

    UserApi.delete_user(user_data["token"])


@pytest.fixture
def ingredient_ids():
    """Валидные ID ингредиентов с сервера."""
    response = OrderApi.get_ingredients()
    data = response.json().get("data", [])
    bun_id = next((item["_id"] for item in data if item.get("type") == "bun"), None)
    main_id = next((item["_id"] for item in data if item.get("type") == "main"), None)
    sauce_id = next((item["_id"] for item in data if item.get("type") == "sauce"), None)
    return [bun_id, main_id, sauce_id]
