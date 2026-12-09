from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[contains(., 'Оформить заказ')]")
    FIRST_INGREDIENT = (By.CSS_SELECTOR, "a[href^='/ingredient/']")
    FIRST_INGREDIENT_COUNTER = (
        By.XPATH,
        "(//a[starts-with(@href, '/ingredient/')])[1]"
        "//div[contains(@class, 'counter_counter')]/p",
    )
    CONSTRUCTOR_DROP_AREA = (By.CSS_SELECTOR, "ul[class*='BurgerConstructor_basket']")
    INGREDIENT_MODAL = (
        By.XPATH,
        "//h2[text()='Детали ингредиента']/ancestor::section",
    )
    MODAL_CLOSE_BUTTON = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened'] button[class*='Modal_modal__close']",
    )
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']")
    ORDER_NUMBER = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened'] h2[class*='Modal_modal__title']",
    )
    ORDER_SUCCESS_MESSAGE = (By.XPATH, "//p[text()='Ваш заказ начали готовить']")
