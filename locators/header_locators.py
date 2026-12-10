from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//a[@href='/' and .//p[text()='Конструктор']]")
    ORDER_FEED_LINK = (By.XPATH, "//a[@href='/feed']")
    PROFILE_LINK = (By.XPATH, "//a[@href='/account']")
