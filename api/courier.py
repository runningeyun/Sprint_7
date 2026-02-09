import requests
import allure
from urls import Urls


class CreateCourierApi:

    @staticmethod
    @allure.step('Отправка запроса на создание курьера')
    def create_courier(body):
        return requests.post(Urls.CREATE_NEW_COURIER, json=body)


class CourierLoginApi:

    @staticmethod
    @allure.step('Отправка запроса на вход курьера в систему')
    def login(body):
        return requests.post(Urls.COURIER_LOGIN, json=body)
