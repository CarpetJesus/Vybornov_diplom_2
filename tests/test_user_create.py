import allure
from api_methods.api_static_methods import Apimethods
from generators import generate_user_data
from helper import get_access_token

class TestUserCreate:

    def test_create_unicue_user(self):
        user_data = generate_user_data()

        response = Apimethods().register_user(user_data)

        assert response.status_code == 200
        assert response.json()['success'] is True


        access_token = get_access_token(user_data)
        Apimethods.delete_user(access_token)
