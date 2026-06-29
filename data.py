import random


USER_NAME = 'Elena'
USER_PASSWORD = 'password123'


NEW_EMAIL = f'new_email{random.randint(1000, 999999)}@mail.ru'
NEW_PASSWORD = 'new_password123321'
NEW_NAME = 'MyNewName'


USER_WITHOUT_EMAIL = {
    'password': USER_PASSWORD,
    'name': USER_NAME
}

USER_WITHOUT_PASSWORD = {
    'email': 'test@mail.ru',
    'name': USER_NAME
}

USER_WITHOUT_NAME = {
    'email': 'test@mail.ru',
    'password': USER_PASSWORD
}


WRONG_LOGIN = {
    'email': 'wrong@mail.ru',
    'password': 'wrong_password'
}

USER_ALREADY_EXISTS_MESSAGE = 'User already exists'
REQUIRED_FIELDS_MESSAGE = 'Email, password and name are required fields'
WRONG_LOGIN_MESSAGE = 'email or password are incorrect'
UNAUTHORIZED_MESSAGE = 'You should be authorised'
NO_INGREDIENTS_MESSAGE = 'Ingredient ids must be provided'