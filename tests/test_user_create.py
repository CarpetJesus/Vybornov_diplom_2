import allure
from api_methods.api_static_methods import Apimethods
from generators import generate_user_data
from helper import get_access_token

class TestUserCreate:

    def test_create_unique_user(self):
        user_data = generate_user_data()

        response = Apimethods().register_user(user_data)

        assert response.status_code == 200
        assert response.json()['success'] is True


        access_token = get_access_token(user_data)
        Apimethods.delete_user(access_token)

    def test_create_existing_user_invalid(self, create_user):
        user_data = create_user[0]

        response = Apimethods().register_user(user_data)

        assert response.status_code == 403
        assert "User already exists" in response.json()['message']

    def test_create_user_without_required_fields_invalid(self):
        user_data = generate_user_data()
        user_data_without_email = user_data.copy()
        del user_data_without_email["email"]

        response = Apimethods().register_user(user_data_without_email)

        assert response.status_code == 403
        assert "Email, password and name are required fields" in response.json()['message']


