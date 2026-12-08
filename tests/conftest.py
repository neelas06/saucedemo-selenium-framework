import re
from pathlib import Path

import pytest

import config
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.driver_factory import create_driver

SCREENSHOT_DIR = Path("reports") / "screenshots"


def pytest_addoption(parser):
    parser.addoption("--browser", default=config.BROWSER, choices=["chrome", "firefox"],
                     help="Browser to run the tests in (default: chrome)")
    parser.addoption("--headless", action="store_true", default=config.HEADLESS,
                     help="Run the browser without a visible window")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store each phase's result on the test item so fixtures can see if it failed."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture
def driver(request):
    drv = create_driver(request.config.getoption("--browser"),
                        request.config.getoption("--headless"))
    yield drv

    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", request.node.name)
        drv.save_screenshot(str(SCREENSHOT_DIR / f"{safe_name}.png"))
    drv.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def inventory_page(login_page, driver):
    """A browser already logged in as the standard user, on the products page."""
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    page = InventoryPage(driver)
    assert page.is_loaded(), "Products page did not load after login"
    return page
