from selenium.webdriver.common.by import By


class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.XPATH, "//form//input")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    NEW_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='Введите новый пароль']")
    SHOW_PASSWORD_BUTTON = (By.CSS_SELECTOR, '.input__icon-action')
