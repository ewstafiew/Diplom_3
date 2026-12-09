import random
import string

import allure
import requests

from data import API_URL


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_user_data():
    return {
        'email': f'{generate_random_string()}@example.com',
        'password': generate_random_string(),
        'name': generate_random_string(),
    }


@allure.step('Создаём тестового пользователя через API')
def register_user(user_data):
    return requests.post(f'{API_URL}/auth/register', json=user_data, timeout=30)


@allure.step('Удаляем тестового пользователя через API')
def delete_user(access_token):
    return requests.delete(
        f'{API_URL}/auth/user',
        headers={'Authorization': access_token},
        timeout=30,
    )


@allure.step('Получаем список ингредиентов через API')
def get_ingredient_ids():
    response = requests.get(f'{API_URL}/ingredients', timeout=30)
    response.raise_for_status()
    return [ingredient['_id'] for ingredient in response.json()['data']]


@allure.step('Создаём заказ через API для подготовки тестовых данных')
def create_order(access_token, ingredient_ids):
    response = requests.post(
        f'{API_URL}/orders',
        headers={'Authorization': access_token},
        json={'ingredients': ingredient_ids},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()['order']['number']
