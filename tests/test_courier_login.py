import allure
import pytest
from helpers import CreateCourier
from api.courier import CourierLoginApi


class TestCourierLogin():

    @allure.title('Успешный логин курьера')
    @allure.description('Успешный вход в систему уже зарегистрированного курьера')
    def test_login_courier_success(self, registrated_courier):
        login = CourierLoginApi.login(registrated_courier)
        login_data = login.json()
        assert login.status_code == 200
        assert 'id' in login_data and isinstance(login_data['id'], int)

    @allure.title('Ошибка 404 при неправильном логине курьера')
    @allure.description('Появление ошибки 404 при попытке войти в систему с неверным логином')
    def test_login_courier_wrong_login_fail(self, registrated_courier):
        registrated_courier['login'] = 'wronglogin1234'
        login = CourierLoginApi.login(registrated_courier)
        assert login.status_code == 404

    @allure.title('Ошибка 404 при неправильном пароле курьера')
    @allure.description('Появление ошибки 404 при попытке войти в систему с неверным паролем')
    def test_login_courier_wrong_password_fail(self, registrated_courier):
        registrated_courier['password'] = 'wrongpassword1234'
        login = CourierLoginApi.login(registrated_courier)
        assert login.status_code == 404

    @pytest.mark.parametrize('field', ['login', 'password'])
    @allure.title('Ошибка 400 при не заполнении обязательного поля при логине курьера')
    def test_login_courier_missing_required_field_fail(self, registrated_courier, field):
        registrated_courier[field] = ''
        login = CourierLoginApi.login(registrated_courier)
        assert login.status_code == 400

    @allure.title('Ошибка 404 при попытке логина под несуществующим пользователем')
    def test_login_with_non_existent_courier_fail(self):
        courier_generator = CreateCourier()
        courier = courier_generator.generate_new_courier()
        login_courier_response = CourierLoginApi.login(courier)
        assert login_courier_response.status_code == 404
