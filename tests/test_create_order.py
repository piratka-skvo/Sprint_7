import allure
import pytest
import requests
from basethings import ORDERS_URL, create_order_payload


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Заказ с цветом {colors}: код 201 и track в теле ответа")
    @pytest.mark.parametrize(
        "colors",
        [["BLACK"], ["GREY"], ["BLACK", "GREY"], []],
        ids=["black", "grey", "both", "no_color"],
    )
    def test_create_order_with_colors(self, colors):
        payload = create_order_payload(colors if colors else None)
        response = requests.post(ORDERS_URL, json=payload)
        assert response.status_code == 201
        assert "track" in response.json()


@allure.feature("Список заказов")
class TestOrdersList:
    @allure.title("Список заказов возвращает массив заказов: код 200")
    def test_orders_list_returns_list(self):
        response = requests.get(ORDERS_URL)
        body = response.json()
        assert response.status_code == 200
        assert "orders" in body
        assert isinstance(body["orders"], list)
