import pytest
import requests
import allure
from helpers.user_helpers import generate_unique_user


@allure.feature('Создание пользователя')
class TestUserRegister:
    
    @allure.title('Создание уникального пользователя')
    def test_create_unique_user_success(self, base_url):
        """Тест: создать уникального пользователя"""
        user_data = generate_unique_user()
        
        response = requests.post(
            f'{base_url}/api/auth/register',
            data=user_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'accessToken' in response.json()
        assert 'refreshToken' in response.json()
        assert response.json()['user']['email'] == user_data['email']
        assert response.json()['user']['name'] == user_data['name']
    
    @allure.title('Создание пользователя, который уже зарегистрирован')
    def test_create_existing_user_fails(self, base_url, create_and_delete_user):
        """Тест: создать пользователя, который уже зарегистрирован"""
        user_data, _ = create_and_delete_user
        
        response = requests.post(
            f'{base_url}/api/auth/register',
            data=user_data
        )
        
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == 'User already exists'
    
    @allure.title('Создание пользователя без одного из обязательных полей')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_missing_field_fails(self, base_url, missing_field):
        """Тест: создать пользователя без одного из обязательных полей"""
        user_data = generate_unique_user()
        del user_data[missing_field]
        
        response = requests.post(
            f'{base_url}/api/auth/register',
            data=user_data
        )
        
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == 'Email, password and name are required fields'