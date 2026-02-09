import allure
import pytest
from helpers import CreateCourier
from api.courier import CreateCourierApi


class TestCreateNewCourier:

    @allure.title('Регистрация нового курьера')
    @allure.description('Регистрация нового курьера с уникальными данными')
    def test_create_new_courier_success(self):
        courier = CreateCourier()
        create_courier_request = CreateCourierApi.create_courier(courier.generate_new_courier())
        assert create_courier_request.status_code == 201 and create_courier_request.json() == {"ok": True}

    @allure.title('Ошибка 409 при создании двух одинаковых курьеров')
    @allure.description('Проверка появлении ошибки 409 при регистрации второго курьера с такими же данными')
    def test_create_duplicate_courier_fail(self):
        courier_generator = CreateCourier()
        courier = courier_generator.register_new_courier_and_return_login_password()
        create_courier_response = CreateCourierApi.create_courier(courier)
        assert create_courier_response.status_code == 409

    @pytest.mark.parametrize('field', ['login', 'password'])
    @allure.title('Ошибка 400 при не заполнении обязательного поля во время создания курьера')
    @allure.description('Проверка появления ошибки 400 при не заполнении обязательного поля')
    def test_create_courier_missing_required_field_fail(self, field):
        courier_generator = CreateCourier()
        courier = courier_generator.generate_new_courier()
        courier[field] = ''
        create_courier_response = CreateCourierApi.create_courier(courier)
        assert create_courier_response.status_code == 400

    @allure.title('Ошибка 409 при регистрации курьера с уже существующим логином')
    def test_create_courier_with_existing_login_fail(self):
        courier_generator = CreateCourier()
        courier_1 = courier_generator.register_new_courier_and_return_login_password()
        courier_2 = courier_generator.generate_new_courier()
        courier_2['login'] = courier_1['login']
        create_courier_response = CreateCourierApi.create_courier(courier_2)
        assert create_courier_response.status_code == 409
