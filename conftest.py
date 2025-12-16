import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from config.settings import BASE_URL, USERNAME, PASSWORD
from utils.element_utils import accept_alert  # your dialog handler
import time

@pytest.fixture(scope="session")
def logged_in_page():
    """
    Launches browser, logs in, and returns a logged-in page object.
    """
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        # Perform login
        login = LoginPage(page)
        login.navigate(BASE_URL)
        login.enter_username(USERNAME)
        login.enter_password(PASSWORD)

        # Handle any login alert/popups
        try:
            page.on("dialog", accept_alert)
        except:
            print("no alert")

        login.click_login()

        # Optional: verify login success
        dashboard_text = login.get_dashboard_header()
        assert dashboard_text == "Dashboard", "Login failed"

        # Provide the logged-in page to tests
        yield page

        # Cleanup
        browser.close()

