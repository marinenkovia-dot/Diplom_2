class Urls:
    BASE_URL = 'https://stellarburgers.education-services.ru/api'

    # Ручки пользователя
    USER_REGISTER = '/auth/register'
    USER_LOGIN = '/auth/login'
    USER_DELETE = '/auth/user'

    # Ручки ингредиентов
    INGREDIENTS = '/ingredients'

    # Ручки заказов
    ORDER = '/orders'


class ErrorMessages:
    # Ошибки для регистрации
    USER_REGISTER_EXISTS = 'User already exists'
    USER_REGISTER_EMPTY_FIELD = 'Email, password and name are required fields'

    # Ошибки для входа
    USER_LOGIN_INCORRECT = 'email or password are incorrect'

    # Ошибки для заказов
    ORDER_NO_INGREDIENTS = 'Ingredient ids must be provided'
