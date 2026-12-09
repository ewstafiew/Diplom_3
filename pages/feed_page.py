import allure

from data import FEED_URL
from locators.feed_page_locators import FeedPageLocators
from pages.header_page import HeaderPage


class FeedPage(HeaderPage):
    """Страница ленты заказов."""

    def open_feed_page(self):
        self.open_page(FEED_URL)
        self.wait_feed_loaded()

    def wait_feed_loaded(self):
        self.wait_element_visible(FeedPageLocators.FEED_TITLE)

    @allure.step('Открываем детали первого заказа')
    def click_first_order(self):
        self.click_element(FeedPageLocators.FIRST_ORDER)

    def get_order_modal_text(self):
        return self.get_text(FeedPageLocators.ORDER_MODAL_TITLE)

    def get_total_orders(self):
        return int(self.get_text(FeedPageLocators.TOTAL_ORDERS))

    def get_today_orders(self):
        return int(self.get_text(FeedPageLocators.TODAY_ORDERS))

    def wait_total_orders_increased(self, initial_value):
        return self.wait_for_condition(
            lambda _: self.get_total_orders() > initial_value, timeout=45)

    def wait_today_orders_increased(self, initial_value):
        return self.wait_for_condition(
            lambda _: self.get_today_orders() > initial_value, timeout=45)

    def is_order_in_feed(self, order_number):
        formatted_number = f'{int(order_number):06d}'
        return self.wait_for_condition(
            lambda _: any(
                formatted_number in element.text
                for element in self.driver.find_elements(*FeedPageLocators.FIRST_ORDER)
            ),
            timeout=45,
        )

    def is_order_in_progress(self, order_number):
        formatted_number = f'{int(order_number):06d}'
        return self.wait_for_condition(
            lambda _: any(
                element.text == formatted_number
                for element in self.driver.find_elements(
                    *FeedPageLocators.IN_PROGRESS_ORDERS)
            ),
            timeout=45,
        )
