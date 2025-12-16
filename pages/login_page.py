from locators.login_locators import LoginLocators
from utils.element_utils import click_element, fill_element
import time

class LoginPage:

    def __init__(self, page):
        self.page = page

    def navigate(self, url):
        self.page.goto(url, wait_until="networkidle")

    def enter_username(self, username):
        self.page.fill(LoginLocators.username, username)

    def enter_password(self, password):
        self.page.fill(LoginLocators.password, password)

    def click_login(self):
        self.page.click(LoginLocators.login_btn)

    def get_dashboard_header(self):
        return self.page.inner_text(LoginLocators.dashboard_heading)
