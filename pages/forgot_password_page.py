import allure

from data import FORGOT_PASSWORD_URL
from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    """Страницы восстановления и сброса пароля."""

    def open_forgot_password_page(self):
        self.open_page(FORGOT_PASSWORD_URL)
        self.wait_element_visible(ForgotPasswordPageLocators.RECOVER_BUTTON)

    @allure.step('Вводим почту и отправляем запрос на восстановление')
    def recover_password(self, email):
        self.set_text(ForgotPasswordPageLocators.EMAIL_INPUT, email)
        self.click_element(ForgotPasswordPageLocators.RECOVER_BUTTON)
        self.wait_element_visible(ForgotPasswordPageLocators.NEW_PASSWORD_INPUT)

    @allure.step('Кликаем по кнопке показать/скрыть пароль')
    def click_show_password(self):
        self.click_element(ForgotPasswordPageLocators.SHOW_PASSWORD_BUTTON)

    def is_password_field_active(self):
        password_input = self.wait_element_visible(
            ForgotPasswordPageLocators.NEW_PASSWORD_INPUT)
        return self.driver.switch_to.active_element == password_input

    def get_password_input_type(self):
        return self.get_attribute(ForgotPasswordPageLocators.NEW_PASSWORD_INPUT, 'type')
