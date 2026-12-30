class Urls:
    BASE_URL = 'https://stellarburgers.education-services.ru'
    REGISTER = f'{BASE_URL}/api/auth/register'
    LOGIN = f'{BASE_URL}/api/auth/login'
    USER = f'{BASE_URL}/api/auth/user'
    INGREDIENTS = f'{BASE_URL}/api/ingredients'
    ORDERS = f'{BASE_URL}/api/orders'


class Messages:
    USER_EXISTS = 'User already exists'
    REQUIRED_FIELDS = 'Email, password and name are required fields'
    INCORRECT_CREDENTIALS = 'email or password are incorrect'
    NO_INGREDIENTS = 'Ingredient ids must be provided'
    SERVER_ERROR = 'Internal Server Error'


# Такого хеша нет в базе, и он неправильного формата
INVALID_INGREDIENT_HASH = 'invalid_hash_123'
