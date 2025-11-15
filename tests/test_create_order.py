import allure
import pytest
from helpers import CreateOrder
from api.order import CreateOrderApi


class TestCreateOrder:

    @pytest.mark.parametrize('color', [
        ['BLACK'],
        ['GREY'],
        ['BLACK', 'GREY'],
        ['']
        ])
    @allure.title('Создание заказа с разным цветом самоката')
    @allure.description('Заказ может создаваться при указании одного цвета, сразу двух или при не указании цвета')
    def test_create_order_with_different_colors(self, color):
        order = CreateOrder()
        body = order.change_scooter_colour(color)
        order_response = CreateOrderApi.create_order(body)
        response_json = order_response.json()
        assert 'track' in response_json and isinstance(response_json['track'], int)
