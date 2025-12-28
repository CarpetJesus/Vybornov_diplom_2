import requests
from curls import *

class Apimethods:
    @staticmethod
    def register_user(data):
        return requests.post(REGISTER_URL, json=data)

    @staticmethod
    def login_user(data):
        return requests.post(LOGIN_URL, json=data)

    @staticmethod
    def delete_user(access_token):
        return requests.delete(USER_URL, headers={'Authorization': access_token})

    @staticmethod
    def create_order(ingredients, access_token=None):
        headers = {'Authorization': access_token} if access_token else {}

        return requests.post(CREATE_ORDER_URL, headers=headers, json={'ingredients': ingredients})

    @staticmethod
    def get_ingredients():
        return requests.get(INGREDIENTS_URL)
