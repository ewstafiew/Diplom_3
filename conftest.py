import os

import pytest
from selenium import webdriver

from data import BASE_URL
from helpers import delete_user, generate_user_data, register_user
from pages.login_page import LoginPage
from pages.main_page import MainPage


def get_browsers():
    return os.environ.get('BROWSERS', 'chrome,firefox').split(',')


@pytest.fixture(params=get_browsers(), ids=get_browsers())
def driver(request):
    if request.param == 'chrome':
        options = webdriver.ChromeOptions()
        if os.environ.get('HEADLESS'):
            options.add_argument('--headless=new')
        options.add_argument('--window-size=1440,1000')
        driver = webdriver.Chrome(options=options)
    elif request.param == 'firefox':
        options = webdriver.FirefoxOptions()
        if os.environ.get('HEADLESS'):
            options.add_argument('-headless')
        driver = webdriver.Firefox(options=options)
    else:
        raise ValueError(f'Неизвестный браузер: {request.param}')

    driver.set_window_size(1440, 1000)
    yield driver
    driver.quit()


@pytest.fixture
def user():
    user_data = generate_user_data()
    response = register_user(user_data)
    assert response.status_code == 200, f'Не удалось создать пользователя: {response.text}'
    access_token = response.json()['accessToken']
    user_data['accessToken'] = access_token

    yield user_data

    delete_user(access_token)


@pytest.fixture
def logged_in_user(driver, user):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(user['email'], user['password'])

    main_page = MainPage(driver)
    main_page.wait_main_page_loaded()
    return user


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open_page(BASE_URL)
    page.wait_main_page_loaded()
    return page
