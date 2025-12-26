import pytest
import allure
from api_methods.api_static_methods import Apimethods
from helper import login_data_for_param
from test_data import login_invalid_data

class TestUserLogin:
    @allure.title("Логин существующего пользователя")
    def test_existing_user_login(self, create_user):
        with allure.step("Получить данные существующего пользователя"):
            login_data = create_user[0]

        with allure.step("Выполнить логин пользователя"):
            response_login = Apimethods.login_user(
                {
                    "email": login_data["email"],
                    "password": login_data["password"]
                }
            )

        with allure.step("Проверить статус код и успешность логина"):
        assert response_login.status_code == 200
        assert response_login.json()["success"] is True

    @allure.title("Логин с некорректным email или паролем — ошибка")
    @pytest.mark.parametrize("payload", login_invalid_data)
    def test_login_with_invalid_email_and_password(self, create_user, payload):
        with allure.step("Получить данные существующего пользователя"):
            user_data = create_user[0]

        with allure.step("Сформировать некорректные данные для логина"):
            login_data = login_data_for_param(
                user_data,
                payload["email_key"],
                payload["password_key"]
            )

        with allure.step("Выполнить логин пользователя"):
            response_login = Apimethods.login_user(login_data)

        with allure.step("Проверить статус код и сообщение об ошибке"):
            assert response_login.status_code == 401
            assert "email or password are incorrect" in response_login.json()["message"]
