import pytest
import requests
import allure
from urls import Urls, Endpoints, ErrorMessages, TestUser


@allure.feature('Логин пользователя')
class TestUserLogin:
    
    @allure.title('Вход под существующим пользователем')
    def test_login_existing_user_success(self):
        login_data = {
            'email': TestUser.EMAIL,
            'password': TestUser.PASSWORD
        }
        
        response = requests.post(
            f'{Urls.BASE_URL}{Endpoints.LOGIN}',
            data=login_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'accessToken' in response.json()
        assert 'refreshToken' in response.json()
        assert response.json()['user']['email'] == TestUser.EMAIL
    
    @allure.title('Вход с неверным логином и паролем')
    @pytest.mark.parametrize('wrong_field', ['email', 'password'])
    def test_login_wrong_credentials_fails(self, wrong_field):
        login_data = {
            'email': TestUser.EMAIL if wrong_field == 'password' else 'wrong@email.com',
            'password': TestUser.PASSWORD if wrong_field == 'email' else 'wrong_password'
        }
        
        response = requests.post(
            f'{Urls.BASE_URL}{Endpoints.LOGIN}',
            data=login_data
        )
        
        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == ErrorMessages.INVALID_CREDENTIALS