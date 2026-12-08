from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    ITEM_NAMES = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, '[data-test="checkout"]')

    def item_names(self):
        self.find(self.TITLE)  # make sure the cart page has loaded
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def remove(self, slug):
        self.click((By.CSS_SELECTOR, f'[data-test="remove-{slug}"]'))

    def go_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver)
