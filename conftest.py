import pytest
import allure
from helpers import CreateCourier


@pytest.fixture(scope='function')
@allure.step('Регистрация курьера')
def registrated_courier():
    courier_generator = CreateCourier()
    courier = courier_generator.register_new_courier_and_return_login_password()
    courier.pop('firstName')
    return courier
