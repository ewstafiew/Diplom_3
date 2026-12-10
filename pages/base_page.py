import allure
from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    """Общие методы для работы с элементами страниц."""

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем страницу {url}')
    def open_page(self, url):
        self.driver.get(url)

    def find_element(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def is_element_active(self, locator):
        element = self.wait_element_visible(locator)
        return self.driver.switch_to.active_element == element

    def wait_element_visible(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator))

    def wait_element_invisible(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator))

    @allure.step('Кликаем по элементу {locator}')
    def click_element(self, locator):
        element = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            'arguments[0].scrollIntoView({block: "center"});', element)
        try:
            element.click()
        except ElementClickInterceptedException:
            # В Firefox скрытый оверлей модального окна иногда перехватывает клик.
            self.driver.execute_script('arguments[0].click();', element)

    @allure.step('Вводим текст в поле {locator}')
    def set_text(self, locator, text):
        element = self.wait_element_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.wait_element_visible(locator).text

    def get_attribute(self, locator, attribute):
        return self.wait_element_visible(locator).get_attribute(attribute)

    def wait_url_contains(self, url_part, timeout=20):
        return WebDriverWait(self.driver, timeout).until(EC.url_contains(url_part))

    def wait_url_to_be(self, url, timeout=20):
        return WebDriverWait(self.driver, timeout).until(EC.url_to_be(url))

    def wait_for_condition(self, condition, timeout=30):
        wait = WebDriverWait(
            self.driver,
            timeout,
            ignored_exceptions=[StaleElementReferenceException],
        )
        return wait.until(condition)

    @allure.step('Перетаскиваем элемент в конструктор бургера')
    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_element_visible(source_locator)
        target = self.wait_element_visible(target_locator)
        self.driver.execute_script(
            """
            const source = arguments[0];
            const target = arguments[1];
            const dataTransfer = new DataTransfer();

            function dispatchEvent(element, eventName) {
                const event = new Event(eventName, {bubbles: true, cancelable: true});
                Object.defineProperty(event, 'dataTransfer', {value: dataTransfer});
                element.dispatchEvent(event);
            }

            dispatchEvent(source, 'dragstart');
            dispatchEvent(target, 'dragenter');
            dispatchEvent(target, 'dragover');
            dispatchEvent(target, 'drop');
            dispatchEvent(source, 'dragend');
            """,
            source,
            target,
        )
