import allure

from data import FORGOT_PASSWORD_URL, RECOVERY_EMAIL, RESET_PASSWORD_URL
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage


@allure.feature('Восстановление пароля')
class TestPasswordRecovery:

    @allure.title('Переход на страницу восстановления пароля')
    def test_open_password_recovery_page(self, driver):
        login_page = LoginPage(driver)
        login_page.open_login_page()

        login_page.click_recover_password()

        assert login_page.wait_url_to_be(FORGOT_PASSWORD_URL), \
            'Не открылась страница восстановления пароля'

    @allure.title('Ввод почты и переход к сбросу пароля')
    def test_recover_password_with_email(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open_forgot_password_page()

        forgot_password_page.recover_password(RECOVERY_EMAIL)

        assert forgot_password_page.wait_url_to_be(RESET_PASSWORD_URL), \
            'После ввода почты не открылась страница сброса пароля'

    @allure.title('Кнопка показать/скрыть пароль активирует поле')
    def test_show_password_makes_field_active(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open_forgot_password_page()
        forgot_password_page.recover_password(RECOVERY_EMAIL)

        forgot_password_page.click_show_password()

        assert forgot_password_page.is_password_field_active(), \
            'Поле пароля не стало активным'
        assert forgot_password_page.get_password_input_type() == 'text', \
            'Пароль не стал видимым после клика на кнопку'
