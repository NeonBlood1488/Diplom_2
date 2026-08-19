import allure
import pytest
import requests
from data.constants import BASE_URL, MESSAGE_INGREDIENTS_REQUIRED

@allure.epic("Заказы")
@allure.feature("Создание заказа")
class TestOrderCreation:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, auth_token, ingredient_ids):
        payload = {"ingredients": ingredient_ids}
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = requests.post(f"{BASE_URL}/orders", json=payload, headers=headers)
        assert response.status_code == 200
        json_data = response.json()
        assert json_data["success"] is True
        assert "order" in json_data
        assert "number" in json_data["order"]

    @allure.title("Создание заказа без авторизации, но с ингредиентами")
    def test_create_order_without_auth(self, ingredient_ids):
        payload = {"ingredients": ingredient_ids}
        response = requests.post(f"{BASE_URL}/orders", json=payload)
        assert response.status_code == 401   # По документации ожидается 401, но возвращает 200 - это баг

    @allure.title("Создание заказа с авторизацией, но без ингредиентов")
    def test_create_order_without_ingredients(self, auth_token):
        payload = {"ingredients": []}
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = requests.post(f"{BASE_URL}/orders", json=payload, headers=headers)
        assert response.status_code == 400
        json_data = response.json()
        assert json_data["success"] is False
        assert json_data["message"] == MESSAGE_INGREDIENTS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_ingredient_hash(self, auth_token):
        invalid_ingredients = ["invalid_hash_1", "invalid_hash_2"]
        payload = {"ingredients": invalid_ingredients}
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = requests.post(f"{BASE_URL}/orders", json=payload, headers=headers)
        assert response.status_code == 500
