import allure

from data import BASE_URL, DEFAULT_ORDER_NUMBER
from locators.main_page_locators import MainPageLocators
from pages.header_page import HeaderPage


class MainPage(HeaderPage):
    """Главная страница и конструктор бургера."""

    def wait_main_page_loaded(self):
        self.wait_element_visible(MainPageLocators.CONSTRUCTOR_TITLE)
        self.wait_element_invisible(MainPageLocators.MODAL_OVERLAY)

    @allure.step('Открываем детали первого ингредиента')
    def click_first_ingredient(self):
        self.click_element(MainPageLocators.FIRST_INGREDIENT)

    def get_ingredient_modal_text(self):
        return self.get_text(MainPageLocators.INGREDIENT_MODAL)

    @allure.step('Закрываем всплывающее окно')
    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_element_invisible(MainPageLocators.INGREDIENT_MODAL)

    def is_ingredient_modal_closed(self):
        modals = self.driver.find_elements(*MainPageLocators.INGREDIENT_MODAL)
        return all(not modal.is_displayed() for modal in modals)

    def get_first_ingredient_counter(self):
        counter = self.get_text(MainPageLocators.FIRST_INGREDIENT_COUNTER)
        return int(counter)

    @allure.step('Добавляем первый ингредиент в заказ')
    def add_first_ingredient_to_order(self):
        initial_counter = self.get_first_ingredient_counter()
        self.drag_and_drop(
            MainPageLocators.FIRST_INGREDIENT,
            MainPageLocators.CONSTRUCTOR_DROP_AREA,
        )
        self.wait_for_condition(
            lambda _: self.get_first_ingredient_counter() > initial_counter)
        return initial_counter

    @allure.step('Нажимаем «Оформить заказ»')
    def place_order(self):
        self.click_element(MainPageLocators.PLACE_ORDER_BUTTON)

    def get_order_number(self):
        self.wait_element_visible(MainPageLocators.ORDER_SUCCESS_MESSAGE)
        self.wait_for_condition(
            lambda _: self.get_text(MainPageLocators.ORDER_NUMBER).isdigit()
            and self.get_text(MainPageLocators.ORDER_NUMBER) != DEFAULT_ORDER_NUMBER,
            timeout=60,
        )
        return self.get_text(MainPageLocators.ORDER_NUMBER)

    def is_order_success_message_visible(self):
        return self.wait_element_visible(
            MainPageLocators.ORDER_SUCCESS_MESSAGE).is_displayed()

    @allure.step('Закрываем окно успешного заказа')
    def close_order_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_element_invisible(MainPageLocators.ORDER_NUMBER)

    @allure.step('Собираем бургер и оформляем заказ')
    def create_order(self):
        self.add_first_ingredient_to_order()
        self.place_order()
        return self.get_order_number()

    def open_main_page(self):
        self.open_page(BASE_URL)
        self.wait_main_page_loaded()
