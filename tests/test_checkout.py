import pytest

from pages.inventory_page import BACKPACK, BIKE_LIGHT

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_complete_purchase_end_to_end(inventory_page):
    inventory_page.add_to_cart(BACKPACK)    # $29.99
    inventory_page.add_to_cart(BIKE_LIGHT)  # $9.99
    checkout = inventory_page.open_cart().go_to_checkout()
    checkout.fill_information("Test", "User", "600001")
    checkout.continue_to_overview()

    subtotal, tax, total = checkout.subtotal(), checkout.tax(), checkout.total()
    assert subtotal == pytest.approx(39.98)
    assert tax == pytest.approx(subtotal * 0.08, abs=0.01)
    assert total == pytest.approx(subtotal + tax, abs=0.01)

    checkout.finish()
    assert checkout.confirmation_message() == "Thank you for your order!"


@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        ("", "User", "600001", "First Name is required"),
        ("Test", "", "600001", "Last Name is required"),
        ("Test", "User", "", "Postal Code is required"),
    ],
    ids=["missing_first_name", "missing_last_name", "missing_postal_code"],
)
def test_checkout_form_validation(inventory_page, first, last, postal, expected_error):
    inventory_page.add_to_cart(BACKPACK)
    checkout = inventory_page.open_cart().go_to_checkout()
    checkout.fill_information(first, last, postal)
    checkout.continue_to_overview()
    assert expected_error in checkout.error_message()
