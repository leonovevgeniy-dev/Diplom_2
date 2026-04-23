import pytest
import requests
from helpers.user_helpers import generate_unique_user


class Config:
    BASE_URL = 'https://stellarburgers.education-services.ru'


@pytest.fixture
def base_url():
    return Config.BASE_URL


@pytest.fixture
def get_ingredients(base_url):
    """Получает реальные ID ингредиентов из API"""
    response = requests.get(f'{base_url}/api/ingredients')
    if response.status_code == 200:
        ingredients = response.json().get('data', [])
        # Берём первые два ингредиента
        return [ing['_id'] for ing in ingredients[:2]]
    return ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]  # fallback


@pytest.fixture
def create_and_delete_user(base_url):
    """Создаёт пользователя перед тестом и удаляет после"""
    user_data = generate_unique_user()
    
    # Регистрация пользователя
    response = requests.post(
        f'{base_url}/api/auth/register',
        data=user_data
    )
    
    if response.status_code == 200:
        access_token = response.json().get('accessToken', '').replace('Bearer ', '')
        yield user_data, access_token
        
        # Удаление пользователя после теста
        if access_token:
            requests.delete(
                f'{base_url}/api/auth/user',
                headers={'Authorization': f'Bearer {access_token}'}
            )
    else:
        yield user_data, None


@pytest.fixture
def auth_headers(create_and_delete_user):
    """Фикстура: заголовки с авторизацией"""
    _, token = create_and_delete_user
    if token:
        return {'Authorization': f'Bearer {token}'}
    return {}


@pytest.fixture
def invalid_ingredient_id():
    """Фикстура: невалидный ID ингредиента"""
    from helpers.user_helpers import generate_invalid_ingredient_hash
    return generate_invalid_ingredient_hash()