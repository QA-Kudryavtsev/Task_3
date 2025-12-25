import allure
import pytest
from web_locators.locators import OrdersPageLocators, MainPageLocators


class TestCreateOrder:
    @allure.title('Проверка появления всплывающего окна с деталями при клике на заказ')
    @allure.description('Кликаем на заказ и проверяем, что появилось всплывающее окно с деталями')
    def test_get_order_popup(self, pages):
        pages.overlay_delete_wait()
        pages.click_orders_list_button()
        pages.click_order()
        assert pages.check_order_structure() == True

    @allure.title('При создании заказа этот заказ отображается как в истории заказов в ЛК профиля, так и в Ленте заказов')
    @allure.description('Создаем заказ и проверяем есть ли он в истории заказов и есть ли этот же заказ в Ленте заказов')
    def test_find_order_in_list(self, pages, login):
        pages.overlay_delete_wait()
        pages.add_filling_to_order()
        pages.click_order_button()
        pages.check_show_window_with_order_id()
        order_number = pages.get_with_order_id()
        pages.overlay_delete_wait()
        pages.click_close_modal_order()
        pages.overlay_delete_wait()
        pages.js_click(MainPageLocators.PROFILE_BUTTON)
        pages.click_order_history_button()
        is_order_id_found_at_history = pages.is_order_id_found_at_history(order_number)
        pages.click_orders_list_button()
        is_order_id_found_at_feed = pages.is_order_id_found_at_feed(order_number)
        assert is_order_id_found_at_history and is_order_id_found_at_feed, "Заказы в истории и в ленте не совпадают"

    @allure.title('При создании заказа, происходит увеличения значения счетчиков заказов "Выполнено за все время"/"Выполнено за сегодня"')
    @allure.description('Сверяем счетчик заказов "Выполнено за все время" / "Выполнено за сегодня" до создания заказа и после создания заказа '
                        'Счетчик должен увеличиться')
    @pytest.mark.parametrize('counter', [OrdersPageLocators.TOTAL_ORDER_COUNT, OrdersPageLocators.DAILY_ORDER_COUNT])
    def test_today_orders_counter(self, pages, login, counter):
        pages.overlay_delete_wait()
        pages.click_orders_list_button()
        prev_counter_value = int(pages.get_total_order_count_daily(counter)) #<- было prev_counter_value = pages.get_total_order_count_daily(counter)
        pages.click_constructor_button()
        pages.add_filling_to_order()
        pages.click_order_button()
        pages.overlay_delete_wait()
        pages.js_click(MainPageLocators.CLOSE_MODAL_ORDER) # <- pages.click_close_modal_order() заменил на js клик т.к. не кликает после создания заказа через оверлей
        pages.overlay_delete_wait()
        pages.click_orders_list_button()
        current_counter_value = int(pages.get_total_order_count_daily(counter)) #<- было current_counter_value = pages.get_total_order_count_daily(counter)
        pages.wait_for_text_to_be_present_in_element(counter, str(prev_counter_value + 1))
        assert current_counter_value > prev_counter_value, "Заказ не создался, counter не сработал"

    @allure.title('Проверка отображения номера заказа в разделе "В работе"')
    @allure.description('Получаем номер нового заказа, и проверяем, что номер заказа появился в разделе "В работе"')
    def test_new_order_appears_in_work_list(self, pages, login):
        pages.overlay_delete_wait()
        pages.add_filling_to_order()
        pages.click_order_button()
        order_number = pages.get_with_order_id()
        pages.overlay_delete_wait()
        pages.click_close_modal_order()
        pages.overlay_delete_wait()
        pages.click_orders_list_button()
        pages.wait_for_text_to_be_present_in_element(OrdersPageLocators.NUMBER_IN_PROGRESS, order_number)
        order_in_progress = pages.get_user_order_in_progress()
        assert order_number.strip() == order_in_progress.strip()