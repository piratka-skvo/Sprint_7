import pytest
import requests
from basethings import (
    COURIER_URL,
    LOGIN_URL,
    ORDERS_URL,
    create_order_payload,
    generate_random_string,
    )

@pytest.fixture() #данные для создания курьера; очистка — после теста
def courier_data():
    data = {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string(),
    }
    yield data

    login_response = requests.post(LOGIN_URL, data={"login": data["login"], "password": data["password"]})
    if login_response.status_code == 200:
        requests.delete(f"{COURIER_URL}/{login_response.json()['id']}")

@pytest.fixture() #предусловие: курьер уже зарегистрирован
def registered_courier(courier_data):
    requests.post(COURIER_URL, data=courier_data)
    return courier_data

@pytest.fixture() #id курьера из логина — нужен для «Принять заказ» и «Удалить курьера»
def courier_id(registered_courier):    
    response = requests.post(LOGIN_URL, data={"login": registered_courier["login"], "password": registered_courier["password"]})
    return response.json().get("id")

@pytest.fixture() #создаёт заказ и возвращает его track
def order_track():
    response = requests.post(ORDERS_URL, json=create_order_payload())
    return response.json().get("track")
