import allure
import pytest
import requests
from basethings import COURIER_URL, LOGIN_URL, generate_random_string

@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.title("Курьера можно создать: код 201 и ok: true")
    def test_create_courier_success(self, courier_data):
        response = requests.post(COURIER_URL, data=courier_data)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух курьеров с одинаковым логином: код 409")
    def test_create_courier_duplicate_login_error(self, registered_courier):
        response = requests.post(COURIER_URL, data=registered_courier)
        assert response.status_code == 409
        assert "message" in response.json()

    @allure.title("Без обязательного поля {missing_field} курьер не создаётся: код 400")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_field_error(self, courier_data, missing_field):
        payload = dict(courier_data)
        del payload[missing_field]
        response = requests.post(COURIER_URL, data=payload)
        assert response.status_code == 400
        assert "message" in response.json()

    @allure.title("Логин, который уже есть, при создании возвращает ошибку: код 409")
    def test_create_courier_with_existing_login_error(self, registered_courier):
        payload = dict(registered_courier)
        payload["password"] = generate_random_string()
        response = requests.post(COURIER_URL, data=payload)
        assert response.status_code == 409

@allure.feature("Логин курьера")
class TestLoginCourier:
    @allure.title("Курьер может авторизоваться: код 200 и в ответе есть id")
    def test_login_success(self, registered_courier):
        response = requests.post(LOGIN_URL, data={"login": registered_courier["login"], "password": registered_courier["password"]})
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Авторизация с неверным паролем: код 404")
    def test_login_wrong_password_error(self, registered_courier):
        response = requests.post(LOGIN_URL, data={"login": registered_courier["login"], "password": "wrong_password"})
        assert response.status_code == 404

    @allure.title("Без поля {missing_field} авторизация невозможна: код 400")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_missing_field_error(self, registered_courier, missing_field):
        payload = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }
        del payload[missing_field]
        response = requests.post(LOGIN_URL, data=payload)
        assert response.status_code == 400

    @allure.title("Авторизация под несуществующим пользователем: код 404")
    def test_login_nonexistent_user_error(self):
        response = requests.post(LOGIN_URL, data={"login": generate_random_string(), "password": generate_random_string()})
        assert response.status_code == 404
