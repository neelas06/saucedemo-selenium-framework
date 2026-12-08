import re

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


def _money(text):
    """'Item total: $39.98' -> 39.98"""
    return float(re.search(r"\$([\d.]+)", text).group(1))


class CheckoutPage(BasePage):
    FIRST_NAME = (By.CSS_SELECTOR, '[data-test="firstName"]')
    LAST_NAME = (By.CSS_SELECTOR, '[data-test="lastName"]')
    POSTAL_CODE = (By.CSS_SELECTOR, '[data-test="postalCode"]')
    CONTINUE = (By.CSS_SELECTOR, '[data-test="continue"]')
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')
    SUBTOTAL = (By.CSS_SELECTOR, '[data-test="subtotal-label"]')
    TAX = (By.CSS_SELECTOR, '[data-test="tax-label"]')
    TOTAL = (By.CSS_SELECTOR, '[data-test="total-label"]')
    FINISH = (By.CSS_SELECTOR, '[data-test="finish"]')
    COMPLETE_HEADER = (By.CSS_SELECTOR, '[data-test="complete-header"]')

    def fill_information(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)

    def continue_to_overview(self):
        self.click(self.CONTINUE)

    def error_message(self):
        return self.text_of(self.ERROR)

    def subtotal(self):
        return _money(self.text_of(self.SUBTOTAL))

    def tax(self):
        return _money(self.text_of(self.TAX))

    def total(self):
        return _money(self.text_of(self.TOTAL))

    def finish(self):
        self.click(self.FINISH)

    def confirmation_message(self):
        return self.text_of(self.COMPLETE_HEADER)
