import pytest
import requests
from helpers.data_generator import generate_random_email, generate_random_password, generate_random_name

BASE_URL = "https://stellarburgers.education-services.ru/api"

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def random_user_data():
    return {
        "email": generate_random_email(),
        "password": generate_random_password(),
        "name": generate_random_name()}

@pytest.fixture
def created_user(random_user_data, base_url):
    response = requests.post(f"{base_url}/auth/register", json=random_user_data)
    user_data = response.json()
    if response.status_code == 200:
        access_token = user_data.get("accessToken", "").replace("Bearer ", "")
        user_data["accessToken"] = access_token
        user_data["refreshToken"] = user_data.get("refreshToken")
    yield user_data
    if response.status_code == 200:
        headers = {"Authorization": f"Bearer {access_token}"}
        requests.delete(f"{base_url}/auth/user", headers=headers)

@pytest.fixture
def auth_token(created_user):
    return created_user.get("accessToken")

@pytest.fixture
def ingredient_ids(base_url):
    response = requests.get(f"{base_url}/ingredients")
    if response.status_code != 200:
        pytest.fail("Не удалось получить список ингредиентов")
    data = response.json()
    ingredients = data.get("data", [])
    return [ing["_id"] for ing in ingredients[:2]] if ingredients else []
