import allure

from data import LOGIN_URL, ORDER_HISTORY_URL, PROFILE_URL
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage


@allure.feature('Личный кабинет')
class TestProfile:

    @allure.title('Переход в личный кабинет')
    def test_open_profile(self, driver, logged_in_user):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)

        main_page.click_profile()

        assert profile_page.wait_url_to_be(PROFILE_URL), \
            'Не открылась страница личного кабинета'
        assert profile_page.is_profile_description_visible(), \
            'На странице профиля нет описания раздела'

    @allure.title('Переход в историю заказов')
    def test_open_order_history(self, driver, logged_in_user):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)
        main_page.click_profile()
        profile_page.wait_profile_loaded()

        profile_page.click_order_history()

        assert profile_page.wait_url_to_be(ORDER_HISTORY_URL), \
            'Не открылась страница истории заказов'

    @allure.title('Выход из аккаунта')
    def test_logout(self, driver, logged_in_user):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)
        login_page = LoginPage(driver)
        main_page.click_profile()
        profile_page.wait_profile_loaded()

        profile_page.logout()

        assert login_page.wait_url_to_be(LOGIN_URL), \
            'После выхода не открылась страница входа'
        assert login_page.is_login_button_visible(), \
            'После выхода не отображается кнопка входа'
