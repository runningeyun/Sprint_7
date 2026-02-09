import random
import string
import allure
from data import CourierBody, OrderBody
from api.courier import CreateCourierApi


class CreateCourier:
    """Методы для создания нового курьера"""

    def _generate_random_string(self, length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    @allure.step('Генерация body для регистрации нового курьера')
    def generate_new_courier(self):
        login_data = CourierBody.CREATE_COURIER_BODY.copy()
        login_data["login"] = self._generate_random_string(10)
        login_data["password"] = self._generate_random_string(10)
        login_data["firstName"] = self._generate_random_string(10)
        return login_data

    @allure.step('Регистрация нового курьера и получение данных из body которые использовались при регистрации')
    def register_new_courier_and_return_login_password(self):
        payload = self.generate_new_courier()
        response = CreateCourierApi.create_courier(payload)

        if response.status_code == 201:
            return payload


class CreateOrder:

    @allure.step('Смена цвета самоката')
    def change_scooter_colour(self, color):
        data = OrderBody.CREATE_ORDER_BODY
        data['color'] = color
        return data
