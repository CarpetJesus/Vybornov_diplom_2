import allure
from api_methods.api_static_methods import Apimethods
from helper import get_ingredinets_list

class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, create_user):
        with allure.step("Получить данные пользователя и access token"):
            user_data = create_user

        with allure.step("Получить список ингредиентов"):
            ingredient_ids = [get_ingredinets_list()[0]['_id']]

        with allure.step("Создать заказ"):
            response = Apimethods.create_order(ingredient_ids, user_data[1])

        with allure.step("Проверить успешное создание заказа"):
            assert response.status_code == 200
            assert response.json()['success'] is True

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        with allure.step("Получить список ингредиентов"):
            ingredient_ids = [get_ingredinets_list()[0]['_id']]

        with allure.step("Создать заказ"):
            response = Apimethods.create_order(ingredient_ids)

        with allure.step("Проверить успешный ответ"):
            assert response.status_code == 200
            assert response.json()['success'] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_invalid(self, create_user):
        with allure.step("Получить access token пользователя"):
            user_data = create_user

        with allure.step("Отправить запрос без ингредиентов"):
            response = Apimethods.create_order([], user_data[1])

        with allure.step("Проверить сообщение об ошибке"):
            assert response.status_code == 400
            assert  "Ingredient ids must be provided" in response.json()['message']

    @allure.title("Создание заказа с невалидным хешем ингредиента")
    def test_create_order_invalid_hash(self, create_user):
        with allure.step("Получить access token пользователя"):
            user_data = create_user

        with allure.step("Отправить запрос с невалидным хешем ингредиента"):
            ingredient_ids = ['invalid_hash' + get_ingredinets_list()[0]['_id']]

        with allure.step("Создать заказ"):
            response = Apimethods.create_order(ingredient_ids, user_data[1])

        with allure.step("Проверить сообщение об ошибке"):
            assert response.status_code == 500
