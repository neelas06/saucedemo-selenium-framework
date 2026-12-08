import pytest

from pages.inventory_page import BACKPACK, BACKPACK_NAME, BIKE_LIGHT, BIKE_LIGHT_NAME

pytestmark = pytest.mark.regression


def test_added_items_appear_in_cart(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    cart = inventory_page.open_cart()
    assert sorted(cart.item_names()) == sorted([BACKPACK_NAME, BIKE_LIGHT_NAME])


def test_removing_item_from_cart(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    cart = inventory_page.open_cart()
    assert cart.item_names() == [BACKPACK_NAME]
    cart.remove(BACKPACK)
    assert cart.item_names() == []
