import allure
from api_methods.api_static_methods import Apimethods
from helper import get_access_token, get_ingredinets_list
from generators import generate_user_data

class TestCreateOrder:
    def test_create_order_with_auth(self, create_user):
        user_data = create_user

        ingredient_ids = [get_ingredinets_list()[0]['_id']]

        response = Apimethods.create_order(ingredient_ids, user_data[1])

        assert response.status_code == 200
        assert response.json()['success'] is True

    def test_create_order_without_auth(self):
        ingredient_ids = [get_ingredinets_list()[0]['_id']]
        response = Apimethods.create_order(ingredient_ids)

        assert response.status_code == 200
        assert response.json()['success'] is True

    def test_create_order_without_ingredients_invalid(self, create_user):
        user_data = create_user

        response = Apimethods.create_order([], user_data[1])

        assert response.status_code == 400
        assert  "Ingredient ids must be provided" in response.json()['message']

    def test_create_order_invalid_hash(self, create_user):
        user_data = create_user

        ingredient_ids = ['invalid_hash' + get_ingredinets_list()[0]['_id']]
        response = Apimethods.create_order(ingredient_ids, user_data[1])

        assert response.status_code == 500




