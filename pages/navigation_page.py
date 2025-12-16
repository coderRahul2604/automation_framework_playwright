from utils.element_utils import click_element, wait_for_element, get_element_text
from locators.navigation_locators import navigation

class navigation_page:

    def __init__(self, page):
        self.page = page

    def navigation_windows(self):
        # nav_items = "//li[@class='oxd-main-menu-item-wrapper']"

        # Count items
        self.page.wait_for_load_state("networkidle")

        items = self.page.locator(navigation.nav_options)
        count = items.count()
        print("Total menu items:", count)

        for i in range(count):

            # !! Always re-fetch the locator inside the loop
            items = self.page.locator(navigation.nav_options)
            item = items.nth(i)
            selector = navigation.nav_options
            locators = selector + f"[{i+1}]"
            get_element_text(self.page, locators)

            print(f"Clicking menu #{i + 1}")

            # Maintenance menu (#11 → index 10)
            if i == 9:

                print("➡ Maintenance page clicked")
                self.page.wait_for_load_state("networkidle")
                self.page.go_back()
                print(f"menu {i+1} okay")
                continue

            # Normal menu clicks
            item.click()
            print(f"menu {i+1} okay")
            self.page.wait_for_load_state("networkidle")

    def navigation_mobile(self):

        # Set mobile window size
        self.page.set_viewport_size({"width": 400, "height": 900})
        self.page.wait_for_load_state("networkidle")

        nav_xpath = navigation.nav_options     
        mobile_btn = navigation.mobile_view_nav
        close_btn = navigation.cross_tag

        items = self.page.locator(nav_xpath)
        count = items.count()
        print("Mobile menu items:", count)

        for i in range(count):
            # Always open mobile drawer first
            click_element(self.page, mobile_btn, 5000)
            items = self.page.locator(nav_xpath)
            item = items.nth(i)
            locator = nav_xpath + f"[{i+1}]"
            get_element_text(self.page, locator)
            

            # Special case → Maintenance
            if i == 9:
                print("Mobile: Maintenance clicked, requires password")
                item.click()
                self.page.wait_for_timeout(800)
                self.page.go_back()
                self.page.reload()
                self.page.wait_for_load_state("networkidle")
                continue

            # Normal menu clicks
            item.click()
            print(f"Mobile menu {i+1} OK")
            self.page.wait_for_timeout(3000)
        
    
