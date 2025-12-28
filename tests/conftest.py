import pytest
from generators import generate_user_data
from helper import get_access_token
from api_methods.api_static_methods import Apimethods


@pytest.fixture
def create_user():
    user_data = generate_user_data()
    Apimethods().register_user(user_data)

    access_token = get_access_token(user_data)

    yield [user_data, access_token]

    Apimethods().delete_user(access_token)
