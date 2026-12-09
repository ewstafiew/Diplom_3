import allure

from data import BASE_URL, FEED_URL
from pages.feed_page import FeedPage
from pages.main_page import MainPage


@allure.feature('Основной функционал')
class TestMainFunctionality:

    @allure.title('Переход в конструктор из ленты заказов')
    def test_open_constructor(self, driver):
        feed_page = FeedPage(driver)
        main_page = MainPage(driver)
        feed_page.open_feed_page()

        feed_page.click_constructor()

        assert main_page.wait_url_to_be(f'{BASE_URL}/'), \
            'Не открылась главная страница конструктора'
        main_page.wait_main_page_loaded()

    @allure.title('Переход в ленту заказов из конструктора')
    def test_open_order_feed(self, main_page):
        feed_page = FeedPage(main_page.driver)

        main_page.click_order_feed()

        assert feed_page.wait_url_to_be(FEED_URL), \
            'Не открылась лента заказов'
        feed_page.wait_feed_loaded()

    @allure.title('Клик по ингредиенту открывает окно с деталями')
    def test_open_ingredient_details(self, main_page):
        main_page.click_first_ingredient()

        modal_text = main_page.get_ingredient_modal_text()

        assert 'Детали ингредиента' in modal_text, \
            f'Не открылось окно деталей ингредиента: {modal_text}'

    @allure.title('Окно деталей ингредиента закрывается крестиком')
    def test_close_ingredient_details(self, main_page):
        main_page.click_first_ingredient()
        main_page.get_ingredient_modal_text()

        main_page.close_modal()

        assert main_page.is_ingredient_modal_closed(), \
            'Окно деталей ингредиента не закрылось'

    @allure.title('Добавление ингредиента увеличивает его счётчик')
    def test_ingredient_counter_increases(self, main_page):
        initial_counter = main_page.add_first_ingredient_to_order()

        actual_counter = main_page.get_first_ingredient_counter()

        assert actual_counter > initial_counter, \
            f'Счётчик не увеличился: было {initial_counter}, стало {actual_counter}'

    @allure.title('Авторизованный пользователь может оформить заказ')
    def test_authorized_user_can_create_order(self, driver, logged_in_user):
        main_page = MainPage(driver)

        order_number = main_page.create_order()

        assert main_page.is_order_success_message_visible(), \
            'Не появилось сообщение об успешном создании заказа'
        assert order_number.isdigit(), \
            f'В окне заказа отображается некорректный номер: {order_number}'
