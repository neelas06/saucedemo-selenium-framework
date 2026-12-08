import pytest

from pages.inventory_page import BACKPACK, BIKE_LIGHT

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_six_products_are_listed(inventory_page):
    assert len(inventory_page.item_names()) == 6


@pytest.mark.parametrize(
    "option, expected",
    [
        ("az", lambda names, prices: names == sorted(names)),
        ("za", lambda names, prices: names == sorted(names, reverse=True)),
        ("lohi", lambda names, prices: prices == sorted(prices)),
        ("hilo", lambda names, prices: prices == sorted(prices, reverse=True)),
    ],
    ids=["name_a_to_z", "name_z_to_a", "price_low_to_high", "price_high_to_low"],
)
def test_sorting(inventory_page, option, expected):
    inventory_page.sort_by(option)
    names = inventory_page.item_names()
    prices = inventory_page.item_prices()
    assert expected(names, prices), f"Wrong order for {option}: {names} / {prices}"


def test_cart_badge_tracks_added_and_removed_items(inventory_page):
    assert inventory_page.cart_count() == 0
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    assert inventory_page.cart_count() == 2
    inventory_page.remove_from_cart(BACKPACK)
    assert inventory_page.cart_count() == 1
