from locators.admin_page_locators import admin_locator
from utils.form_utils import fill_form_by_role

class admin_page:
    def __init__(self, page, url):
        self.page = page
        self.url = url
        self.page.goto(url)

    def search_user(self, actions):

        self.actions = actions
        fill_form_by_role(self.page, self.actions)