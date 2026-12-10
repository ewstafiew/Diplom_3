import allure

from locators.profile_page_locators import ProfilePageLocators
from pages.header_page import HeaderPage


class ProfilePage(HeaderPage):
    """Личный кабинет и история заказов пользователя."""

    def wait_profile_loaded(self):
        self.wait_element_visible(ProfilePageLocators.PROFILE_DESCRIPTION)

    def is_profile_description_visible(self):
        return self.wait_element_visible(
            ProfilePageLocators.PROFILE_DESCRIPTION).is_displayed()

    @allure.step('Переходим в «Историю заказов»')
    def click_order_history(self):
        self.click_element(ProfilePageLocators.ORDER_HISTORY_LINK)

    @allure.step('Выходим из аккаунта')
    def logout(self):
        self.click_element(ProfilePageLocators.LOGOUT_BUTTON)

    def get_first_user_order_number(self):
        self.wait_element_visible(ProfilePageLocators.USER_ORDER_LINKS)
        return self.get_text(ProfilePageLocators.USER_ORDER_NUMBER).lstrip('#')
