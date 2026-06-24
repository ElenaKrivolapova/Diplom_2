import pytest
import random

from user import create_user, delete_user
from order import get_ingredients

@pytest.fixture
def user_data():

    random_number = random.randint(1000, 999999)

    return {
        'email': f'test{random_number}@mail.ru',
        'password': 'password123',
        'name': 'Elena'
    }

@pytest.fixture
def authorized_user(user_data):
    response = create_user(user_data)
    token = response.json()['accessToken']
    yield user_data, token

    delete_user(token)

@pytest.fixture
def ingredients():
    response = get_ingredients()
    ingredients = response.json()['data']

    return [
        ingredients[0]['_id'],
        ingredients[1]['_id']
    ]