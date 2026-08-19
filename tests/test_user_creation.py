import allure
import requests
from data.constants import BASE_URL, MESSAGE_USER_ALREADY_EXISTS, MESSAGE_REQUIRED_FIELDS

@allure.epic("Пользователь")
@allure.feature("Создание пользователя")
class TestUserCreation:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, random_user_data):
        response = requests.post(f"{BASE_URL}/auth/register", json=random_user_data)
        assert response.status_code == 200
        json_data = response.json()
        assert json_data["success"] is True
        assert "accessToken" in json_data
        assert json_data["user"]["email"] == random_user_data["email"]
        assert json_data["user"]["name"] == random_user_data["name"]

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, random_user_data, created_user):
        response = requests.post(f"{BASE_URL}/auth/register", json=random_user_data)
        assert response.status_code == 403
        json_data = response.json()
        assert json_data["success"] is False
        assert json_data["message"] == MESSAGE_USER_ALREADY_EXISTS

    @allure.title("Создание пользователя без заполнения обязательного поля (email)")
    def test_create_user_missing_email(self, random_user_data):
        data = random_user_data.copy()
        del data["email"]
        response = requests.post(f"{BASE_URL}/auth/register", json=data)
        assert response.status_code == 403
        json_data = response.json()
        assert json_data["success"] is False
        assert json_data["message"] == MESSAGE_REQUIRED_FIELDS

    @allure.title("Создание пользователя без заполнения обязательного поля (password)")
    def test_create_user_missing_password(self, random_user_data):
        data = random_user_data.copy()
        del data["password"]
        response = requests.post(f"{BASE_URL}/auth/register", json=data)
        assert response.status_code == 403
        json_data = response.json()
        assert json_data["success"] is False
        assert json_data["message"] == MESSAGE_REQUIRED_FIELDS
