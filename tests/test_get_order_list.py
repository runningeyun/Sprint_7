import allure
from api.order import GetOrderApi


class TestGetOrderList:

    @allure.title('Проверка получения списка заказов')
    def test_get_order_list_return_orders_list(self):
        list = GetOrderApi.get_order_list()
        list_json = list.json()
        assert isinstance(list_json, dict)
