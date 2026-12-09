import allure

from locators.header_locators import HeaderLocators
from pages.base_page import BasePage


class HeaderPage(BasePage):
    """Общая шапка страниц Stellar Burgers."""

    @allure.step('Переходим в «Конструктор»')
    def click_constructor(self):
        self.click_element(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step('Переходим в «Ленту заказов»')
    def click_order_feed(self):
        self.click_element(HeaderLocators.ORDER_FEED_LINK)

    @allure.step('Переходим в «Личный кабинет»')
    def click_profile(self):
        self.click_element(HeaderLocators.PROFILE_LINK)
