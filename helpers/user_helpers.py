import random
import string
from faker import Faker

fake = Faker()


def generate_random_string(length=10):
    """Генерирует случайную строку"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))


def generate_unique_user():
    """Генерирует уникального пользователя"""
    email = fake.email()
    password = generate_random_string(8)
    name = fake.first_name()
    
    return {
        "email": email,
        "password": password,
        "name": name
    }


def generate_invalid_ingredient_hash():
    """Генерирует невалидный хеш ингредиента"""
    return generate_random_string(24)