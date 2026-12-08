from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.login_page import LoginPage

# Product slugs (used in data-test attributes) and display names.
BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"
BOLT_TSHIRT = "sauce-labs-bolt-t-shirt"
BACKPACK_NAME = "Sauce Labs Backpack"
BIKE_LIGHT_NAME = "Sauce Labs Bike Light"
BOLT_TSHIRT_NAME = "Sauce Labs Bolt T-Shirt"


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    ITEM_NAMES = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    ITEM_PRICES = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    SORT = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    CART_BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')
    CART_LINK = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.CSS_SELECTOR, '[data-test="logout-sidebar-link"]')

    def is_loaded(self):
        return self.text_of(self.TITLE) == "Products"

    def item_names(self):
        elements = self.wait.until(EC.presence_of_all_elements_located(self.ITEM_NAMES))
        return [e.text for e in elements]

    def item_prices(self):
        elements = self.wait.until(EC.presence_of_all_elements_located(self.ITEM_PRICES))
        return [float(e.text.replace("$", "")) for e in elements]

    def sort_by(self, value):
        """value is one of: az, za, lohi, hilo."""
        Select(self.find(self.SORT)).select_by_value(value)

    def add_to_cart(self, slug):
        self.click((By.CSS_SELECTOR, f'[data-test="add-to-cart-{slug}"]'))

    def remove_from_cart(self, slug):
        self.click((By.CSS_SELECTOR, f'[data-test="remove-{slug}"]'))

    def cart_count(self):
        if self.is_absent(self.CART_BADGE, timeout=2):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)
        return CartPage(self.driver)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
        return LoginPage(self.driver)
