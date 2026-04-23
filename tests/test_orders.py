import pytest
import requests
import allure


@allure.feature('Создание заказа')
class TestOrders:
    
    @allure.title('Создание заказа с авторизацией')
    def test_create_order_with_auth_success(self, base_url, create_and_delete_user, get_ingredients):
        """Тест: создание заказа с авторизацией"""
        _, token = create_and_delete_user
        
        order_data = {
            'ingredients': get_ingredients
        }
        
        response = requests.post(
            f'{base_url}/api/orders',
            json=order_data,
            headers={'Authorization': f'Bearer {token}'}
        )
        
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()
        assert 'number' in response.json()['order']
    
    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_auth_success(self, base_url, get_ingredients):
        """Тест: создание заказа без авторизации"""
        order_data = {
            'ingredients': get_ingredients
        }
        
        response = requests.post(
            f'{base_url}/api/orders',
            json=order_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()
    
    @allure.title('Создание заказа с ингредиентами')
    def test_create_order_with_ingredients_success(self, base_url, get_ingredients):
        """Тест: создание заказа с ингредиентами"""
        order_data = {
            'ingredients': get_ingredients
        }
        
        response = requests.post(
            f'{base_url}/api/orders',
            json=order_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] is True
    
    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients_fails(self, base_url):
        """Тест: создание заказа без ингредиентов"""
        order_data = {
            'ingredients': []
        }
        
        response = requests.post(
            f'{base_url}/api/orders',
            json=order_data
        )
        
        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == 'Ingredient ids must be provided'
    
    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_ingredient_fails(self, base_url, invalid_ingredient_id):
        """Тест: создание заказа с неверным хешем ингредиентов"""
        order_data = {
            'ingredients': [invalid_ingredient_id]
        }
        
        response = requests.post(
            f'{base_url}/api/orders',
            json=order_data
        )
        
        # API может вернуть 400 или 500
        assert response.status_code in [400, 500]