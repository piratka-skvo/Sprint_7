import pytest
import requests
from basethings import (
    COURIER_URL,
    LOGIN_URL,
    ORDERS_URL,
    create_order_payload,
    generate_random_string,
    )

@pytest.fixture() #данные для создания курьера; очистка — после теста, если курьер успел создаться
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


@pytest.fixture()  #создаёт курьера перед тестом и удаляет после него
def new_courier(courier_data):   
    response = requests.post(COURIER_URL, data=courier_data)
    assert response.status_code == 201, f"Курьер не создан: {response.text}"
    yield courier_data["login"], courier_data["password"]


@pytest.fixture() #id курьера из логина — нужен для «Принять заказ» и «Удалить курьера»
def courier_id(new_courier):    
    login, password = new_courier
    response = requests.post(LOGIN_URL, data={"login": login, "password": password})
    assert response.status_code == 200
    return response.json()["id"]


@pytest.fixture() #создаёт заказ и возвращает его track
def order_track():
    response = requests.post(ORDERS_URL, json=create_order_payload())
    assert response.status_code == 201, f"Заказ не создан: {response.text}"
    return response.json()["track"]
