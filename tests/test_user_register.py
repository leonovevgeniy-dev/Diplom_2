import pytest
import requests
import allure
from urls import Urls, Endpoints, ErrorMessages, TestUser


@allure.feature('Создание пользователя')
class TestUserRegister:
    
    @allure.title('Создание уникального пользователя')
    def test_create_unique_user_success(self):
        # Используем уникальные данные для этого теста
        import time
        import random
        unique_email = f"test_{int(time.time())}_{random.randint(1000, 9999)}@yandex.ru"
        
        user_data = {
            "email": unique_email,
            "password": TestUser.PASSWORD,
            "name": TestUser.NAME
        }
        
        response = requests.post(
            f'{Urls.BASE_URL}{Endpoints.REGISTER}',
            data=user_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'accessToken' in response.json()
        assert 'refreshToken' in response.json()
        assert response.json()['user']['email'] == user_data['email']
        assert response.json()['user']['name'] == user_data['name']
        

        token = response.json().get('accessToken', '').replace('Bearer ', '')
        if token:
            requests.delete(
                f'{Urls.BASE_URL}{Endpoints.USER}',
                headers={'Authorization': f'Bearer {token}'}
            )
    
    @allure.title('Создание пользователя, который уже зарегистрирован')
    def test_create_existing_user_fails(self, create_and_delete_user):
        user_data, _, _ = create_and_delete_user
        
        response = requests.post(
            f'{Urls.BASE_URL}{Endpoints.REGISTER}',
            data=user_data
        )
        
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == ErrorMessages.USER_EXISTS
    
    @allure.title('Создание пользователя без одного из обязательных полей')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_missing_field_fails(self, missing_field):
        user_data = {
            "email": TestUser.EMAIL,
            "password": TestUser.PASSWORD,
            "name": TestUser.NAME
        }
        del user_data[missing_field]
        
        response = requests.post(
            f'{Urls.BASE_URL}{Endpoints.REGISTER}',
            data=user_data
        )
        
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == ErrorMessages.REQUIRED_FIELDS