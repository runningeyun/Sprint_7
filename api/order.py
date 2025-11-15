import requests
import allure
from urls import Urls


class CreateOrderApi:

    @staticmethod
    @allure.step('Создание заказа')
    def create_order(data):
        return requests.post(Urls.ORDERS, json=data)


class GetOrderApi:

    @staticmethod
    @allure.step('Получение списка заказов')
    def get_order_list():
        return requests.get(Urls.ORDERS)
