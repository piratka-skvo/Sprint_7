import requests
import random
import string

BASE_URL = "https://qa-scooter.praktikum-services.ru" # базовый url
COURIER_URL = f"{BASE_URL}/api/v1/courier" #ручка создания курьера
LOGIN_URL = f"{BASE_URL}/api/v1/courier/login" #ручка логин курьера
ORDERS_URL = f"{BASE_URL}/api/v1/orders" #ручка получения списка заказов
ACCEPT_ORDER_URL = f"{ORDERS_URL}/accept" #ручка принятия заказа
ORDER_TRACK_URL = f"{ORDERS_URL}/track" #ручка получения заказа по его номеру

# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
def generate_random_string(length=10):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def register_new_courier_and_return_login_password():
# создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    # возвращаем список
    return login_pass 

def create_order_payload(color=None):
    # тело заказа; цвет добавляем только если он передан — так проверяем, что ручка работает и без поля color
    payload = {
        "firstName": "Эля",
        "lastName": "Маг",
        "address": "ул. Пушкина, 12",
        "metroStation": 4,
        "phone": "+7 909 123-45-67",
        "rentTime": 3,
        "deliveryDate": "2027-01-10",
        "comment": "Позвонить за час",
    }
    if color is not None:
        payload["color"] = color
    return payload
