from selenium.webdriver.common.by import By


class ProfilePageLocators:
    PROFILE_DESCRIPTION = (
        By.XPATH,
        "//p[contains(., 'В этом разделе вы можете изменить')]",
    )
    ORDER_HISTORY_LINK = (By.CSS_SELECTOR, "a[href='/account/order-history']")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(., 'Выход')]")
    USER_ORDER_LINKS = (By.CSS_SELECTOR, "a[href^='/account/order-history/']")
    USER_ORDER_NUMBER = (
        By.XPATH,
        "(//a[starts-with(@href, '/account/order-history/')])[1]"
        "//p[contains(@class, 'text_type_digits')][1]",
    )
