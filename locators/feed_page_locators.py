from selenium.webdriver.common.by import By


class FeedPageLocators:
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    FIRST_ORDER = (By.CSS_SELECTOR, "a[href^='/feed/']")
    ORDER_MODAL = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened']")
    ORDER_MODAL_TITLE = (
        By.XPATH,
        "//p[text()='Cостав']/ancestor::section",
    )
    TOTAL_ORDERS = (
        By.XPATH,
        "//p[text()='Выполнено за все время:']/following-sibling::p",
    )
    TODAY_ORDERS = (
        By.XPATH,
        "//p[text()='Выполнено за сегодня:']/following-sibling::p",
    )
    IN_PROGRESS_ORDERS = (
        By.XPATH,
        "//p[text()='В работе:']/following-sibling::ul"
        "[contains(@class, 'OrderFeed_orderListReady')]/li",
    )
