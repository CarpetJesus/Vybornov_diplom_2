import allure
from api_methods.api_static_methods import Apimethods
from generators import generate_user_data
from helper import get_access_token

class TestUserCreate:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        with allure.step("Сгенерировать данные нового пользователя"):
            user_data = generate_user_data()

        with allure.step("Отправить запрос на регистрацию пользователя"):
            response = Apimethods.register_user(user_data)

        with allure.step("Проверить успешный ответ сервера"):
            assert response.status_code == 200
            assert response.json()['success'] is True

        with allure.step("Получить access token и удалить пользователя"):
            access_token = get_access_token(user_data)
            Apimethods.delete_user(access_token)

    @allure.title("Создание уже существующего пользователя — ошибка")
    def test_create_existing_user_invalid(self, create_user):
        with allure.step("Получить данные уже существующего пользователя"):
            user_data = create_user[0]

        with allure.step("Отправить запрос на повторную регистрацию"):
            response = Apimethods().register_user(user_data)

        with allure.step("Проверить, что сервер вернул ошибку"):
            assert response.status_code == 403
            assert "User already exists" in response.json()['message']

    @allure.title("Создание пользователя без обязательных полей — ошибка")
    def test_create_user_without_required_fields_invalid(self):
        with allure.step("Сгенерировать данные пользователя"):
            user_data = generate_user_data()

        with allure.step("Удалить обязательное поле email"):
            user_data_without_email = user_data.copy()
            del user_data_without_email["email"]

        with allure.step("Отправить запрос на регистрацию без email"):
            response = Apimethods().register_user(user_data_without_email)

        with allure.step("Проверить сообщение об ошибке"):
            assert response.status_code == 403
            assert "Email, password and name are required fields" in response.json()['message']
