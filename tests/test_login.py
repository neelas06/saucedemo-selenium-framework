import pytest

import config
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_valid_login(login_page, driver):
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    inventory = InventoryPage(driver)
    assert inventory.is_loaded()
    assert "inventory.html" in driver.current_url


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (config.LOCKED_USER, config.PASSWORD, "locked out"),
        (config.STANDARD_USER, "wrong_password", "do not match"),
        ("not_a_user", config.PASSWORD, "do not match"),
        ("", config.PASSWORD, "Username is required"),
        (config.STANDARD_USER, "", "Password is required"),
    ],
    ids=["locked_out_user", "wrong_password", "unknown_user", "empty_username", "empty_password"],
)
def test_invalid_login_shows_error(login_page, username, password, expected_error):
    login_page.login(username, password)
    assert expected_error in login_page.error_message()


def test_logout_returns_to_login_page(inventory_page):
    login_page = inventory_page.logout()
    assert login_page.is_loaded()


def test_inventory_requires_login(login_page, driver):
    driver.get(f"{config.BASE_URL}/inventory.html")
    assert "logged in" in login_page.error_message()
    assert login_page.is_loaded()
