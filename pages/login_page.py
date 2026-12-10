import allure

from data import LOGIN_URL
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Страница входа в аккаунт."""

    def open_login_page(self):
        self.open_page(LOGIN_URL)
        self.wait_element_visible(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Входим в аккаунт')
    def login(self, email, password):
        self.set_text(LoginPageLocators.EMAIL_INPUT, email)
        self.set_text(LoginPageLocators.PASSWORD_INPUT, password)
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Переходим к восстановлению пароля')
    def click_recover_password(self):
        self.click_element(LoginPageLocators.RECOVER_PASSWORD_LINK)

    def is_login_button_visible(self):
        return self.wait_element_visible(LoginPageLocators.LOGIN_BUTTON).is_displayed()
