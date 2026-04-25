# urls.py
class Urls:
    BASE_URL = 'https://stellarburgers.education-services.ru'


class Endpoints:
    REGISTER = '/api/auth/register'
    LOGIN = '/api/auth/login'
    USER = '/api/auth/user'
    ORDERS = '/api/orders'
    INGREDIENTS = '/api/ingredients'


class ErrorMessages:
    USER_EXISTS = 'User already exists'
    REQUIRED_FIELDS = 'Email, password and name are required fields'
    INVALID_CREDENTIALS = 'email or password are incorrect'
    INGREDIENTS_REQUIRED = 'Ingredient ids must be provided'


class TestUser:
    EMAIL = 'test_lee_diplom2@yandex.ru'
    PASSWORD = 'SecurePass123!'
    NAME = 'Test User'