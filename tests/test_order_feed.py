import allure

from helpers import create_order, get_ingredient_ids
from pages.feed_page import FeedPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage


@allure.feature('Лента заказов')
class TestOrderFeed:

    @allure.title('Клик по заказу открывает окно с деталями')
    def test_open_order_details(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open_feed_page()

        feed_page.click_first_order()

        modal_text = feed_page.get_order_modal_text()
        assert 'Cостав' in modal_text, \
            f'Не открылось окно с составом заказа: {modal_text}'

    @allure.title('Заказ пользователя из истории отображается в ленте')
    def test_user_order_is_visible_in_feed(self, driver, logged_in_user):
        ingredient_ids = get_ingredient_ids()
        order_number = create_order(logged_in_user['accessToken'], ingredient_ids[:2])
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)
        feed_page = FeedPage(driver)
        main_page.click_profile()
        profile_page.wait_profile_loaded()
        profile_page.click_order_history()

        history_order_number = profile_page.get_first_user_order_number()
        profile_page.click_order_feed()
        feed_page.wait_feed_loaded()

        assert int(history_order_number) == order_number, \
            'В истории отображается неверный номер заказа пользователя'
        assert feed_page.is_order_in_feed(order_number), \
            f'Заказ {order_number} не найден в общей ленте'

    @allure.title('После нового заказа увеличивается счётчик за всё время')
    def test_total_orders_counter_increases(self, driver, logged_in_user):
        feed_page = FeedPage(driver)
        main_page = MainPage(driver)
        feed_page.open_feed_page()
        initial_counter = feed_page.get_total_orders()

        main_page.open_main_page()
        main_page.create_order()
        main_page.close_order_modal()
        feed_page.open_feed_page()

        assert feed_page.wait_total_orders_increased(initial_counter), \
            'Счётчик заказов за всё время не увеличился'

    @allure.title('После нового заказа увеличивается счётчик за сегодня')
    def test_today_orders_counter_increases(self, driver, logged_in_user):
        feed_page = FeedPage(driver)
        main_page = MainPage(driver)
        feed_page.open_feed_page()
        initial_counter = feed_page.get_today_orders()

        main_page.open_main_page()
        main_page.create_order()
        main_page.close_order_modal()
        feed_page.open_feed_page()

        assert feed_page.wait_today_orders_increased(initial_counter), \
            'Счётчик заказов за сегодня не увеличился'

    @allure.title('Номер нового заказа появляется в разделе «В работе»')
    def test_new_order_is_in_progress(self, driver, logged_in_user):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        order_number = main_page.create_order()
        main_page.close_order_modal()
        feed_page.open_feed_page()

        assert feed_page.is_order_in_progress(order_number), \
            f'Заказ {order_number} не появился в разделе «В работе»'
