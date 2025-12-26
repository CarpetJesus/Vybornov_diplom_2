from api_methods.api_static_methods import Apimethods

def get_access_token(user_data):
    login_data = {
        "email": user_data["email"],
        "password": user_data["password"]
    }
    response = Apimethods.login_user(login_data)
    return response.json().get("accessToken")