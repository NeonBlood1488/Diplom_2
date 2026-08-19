import allure
import pytest
import requests
from data.constants import BASE_URL, MESSAGE_INVALID_CREDENTIALS

@allure.epic("Пользователь")
@allure.feature("Логин пользователя")
class TestUserLogin:
    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, random_user_data, created_user):
        login_data = {"email": random_user_data["email"],"password": random_user_data["password"]}
        response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        assert response.status_code == 200
        json_data = response.json()
        assert json_data["success"] is True
        assert "accessToken" in json_data
        assert json_data["user"]["email"] == random_user_data["email"]
        assert json_data["user"]["name"] == random_user_data["name"]

    @allure.title("Вход с неверным логином и паролем")
    @pytest.mark.parametrize("email, password", [("wrong@mail.ru", "password123"), ("test@mail.ru", "wrongpass")])
    def test_login_invalid_credentials(self, email, password):
        response = requests.post(f"{BASE_URL}/auth/login", json={"email": email, "password": password})
        assert response.status_code == 401
        json_data = response.json()
        assert json_data["success"] is False
        assert json_data["message"] == MESSAGE_INVALID_CREDENTIALS
