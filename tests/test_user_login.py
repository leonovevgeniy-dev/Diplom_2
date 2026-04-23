import pytest
import requests
import allure


@allure.feature('Логин пользователя')
class TestUserLogin:
    
    @allure.title('Вход под существующим пользователем')
    def test_login_existing_user_success(self, base_url, create_and_delete_user):
        """Тест: вход под существующим пользователем"""
        user_data, _ = create_and_delete_user
        
        login_data = {
            'email': user_data['email'],
            'password': user_data['password']
        }
        
        response = requests.post(
            f'{base_url}/api/auth/login',
            data=login_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'accessToken' in response.json()
        assert 'refreshToken' in response.json()
        assert response.json()['user']['email'] == user_data['email']
    
    @allure.title('Вход с неверным логином и паролем')
    @pytest.mark.parametrize('wrong_field', ['email', 'password'])
    def test_login_wrong_credentials_fails(self, base_url, create_and_delete_user, wrong_field):
        """Тест: вход с неверным логином или паролем"""
        user_data, _ = create_and_delete_user
        
        login_data = {
            'email': user_data['email'] if wrong_field == 'password' else 'wrong@email.com',
            'password': user_data['password'] if wrong_field == 'email' else 'wrong_password'
        }
        
        response = requests.post(
            f'{base_url}/api/auth/login',
            data=login_data
        )
        
        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == 'email or password are incorrect'