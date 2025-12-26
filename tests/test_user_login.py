import pytest
import allure
from api_methods.api_static_methods import Apimethods
from helper import login_data_for_param
from test_data import login_invalid_data

class TestUserLogin:
    def test_existing_user_login(self, create_user):
        login_data = create_user[0]

        response_login = Apimethods.login_user(
            {
                "email": login_data["email"],
                "password": login_data["password"]
            }
        )

        assert response_login.status_code == 200
        assert response_login.json()["success"] is True

    @pytest.mark.parametrize("payload", login_invalid_data)
    def test_login_with_invalid_email_and_password(self, create_user, payload):
        user_data = create_user[0]

        login_data = login_data_for_param(
            user_data,
            payload["email_key"],
            payload["password_key"]
        )

        response_login = Apimethods.login_user(login_data)

        assert response_login.status_code == 401
        assert "email or password are incorrect" in response_login.json()["message"]



