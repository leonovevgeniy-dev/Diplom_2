import pytest
import requests
from urls import Urls, Endpoints, TestUser


@pytest.fixture(scope="session")
def create_and_delete_user():
    """Создаёт пользователя перед тестом и удаляет после (один раз на сессию)"""
    user_data = {
        "email": TestUser.EMAIL,
        "password": TestUser.PASSWORD,
        "name": TestUser.NAME
    }
    
    # Пробуем залогиниться (если пользователь уже существует)
    login_response = requests.post(
        f'{Urls.BASE_URL}{Endpoints.LOGIN}',
        data={"email": TestUser.EMAIL, "password": TestUser.PASSWORD}
    )
    
    if login_response.status_code == 200:
        access_token = login_response.json().get('accessToken', '').replace('Bearer ', '')
        yield user_data, access_token, None
        return
    
    # Регистрируем нового пользователя
    response = requests.post(
        f'{Urls.BASE_URL}{Endpoints.REGISTER}',
        data=user_data
    )
    
    if response.status_code == 200:
        access_token = response.json().get('accessToken', '').replace('Bearer ', '')
        refresh_token = response.json().get('refreshToken', '')
        yield user_data, access_token, refresh_token
        
        # Удаление пользователя после тестов
        if access_token:
            requests.delete(
                f'{Urls.BASE_URL}{Endpoints.USER}',
                headers={'Authorization': f'Bearer {access_token}'}
            )
    else:
        yield user_data, None, None


@pytest.fixture
def get_ingredients():
    """Получает реальные ID ингредиентов из API"""
    response = requests.get(f'{Urls.BASE_URL}{Endpoints.INGREDIENTS}')
    if response.status_code == 200:
        ingredients = response.json().get('data', [])[:2]
        return [ing['_id'] for ing in ingredients]
    return ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]


@pytest.fixture
def invalid_ingredient_id():
    from helpers.user_helpers import generate_invalid_ingredient_hash
    return generate_invalid_ingredient_hash()