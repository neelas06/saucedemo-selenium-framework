# SauceDemo UI Test Automation Framework

![UI Tests](https://github.com/neelas06/saucedemo-selenium-framework/actions/workflows/ci.yml/badge.svg)

A Selenium + Python + pytest framework using the **Page Object Model**, run against the public demo shop [saucedemo.com](https://www.saucedemo.com). It covers login, product listing and sorting, cart and the full checkout flow.

## Highlights
- **Page Object Model**: locators and page actions live in `pages/`; tests contain only intent and assertions.
- **Explicit waits only** (`WebDriverWait`), no `time.sleep()`, so tests are fast and not flaky.
- **Pytest fixtures** for driver setup/teardown and a ready-to-use logged-in session.
- **Data-driven tests** with `parametrize` (invalid logins, sort orders, form validation).
- **Failure screenshots** saved automatically to `reports/screenshots/`.
- **HTML report** (`reports/report.html`) and **GitHub Actions CI** that runs headless Chrome and uploads the report.
- **Markers**: `smoke` (critical path) and `regression` (everything).
- Cross-browser: Chrome (default) and Firefox.

## Project structure
```
saucedemo-selenium-framework/
├── config.py              # base URL, browser, timeout (env-var overridable)
├── pages/                 # page objects: base, login, inventory, cart, checkout
├── tests/                 # conftest.py (fixtures/hooks) + test_*.py
├── utils/driver_factory.py
├── .github/workflows/ci.yml
├── pytest.ini, requirements.txt
```

## Setup
```bash
python -m venv venv
venv\Scripts\activate          # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```
Requires Chrome (or Firefox) installed. Selenium 4 downloads the matching driver automatically.

## Run
```bash
pytest                          # everything, Chrome with a visible window
pytest --headless               # no browser window
pytest -m smoke                 # critical-path tests only
pytest --browser=firefox        # another browser
pytest tests/test_login.py -k locked
```
Open `reports/report.html` after a run. Screenshots of failed tests are in `reports/screenshots/`.

## Test coverage
| Area | Examples |
|---|---|
| Login | valid login, locked-out user, wrong password, empty fields, logout, direct URL access without login |
| Inventory | 6 products shown, sort by name and price (both directions), cart badge count |
| Cart | items appear in cart, remove item |
| Checkout | full purchase with subtotal/tax/total check, required-field validation |

## Notes
- The credentials used are the public demo ones published on saucedemo.com.
- If SauceDemo changes its page markup, update the locators in `pages/` only. That is the point of the POM.
