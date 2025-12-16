from locators.dashboard_locators import dashboard
from utils.element_utils import get_element_text, click_element, read_chart_legend
import time
class dashboard_page:

    def __init__(self, page):
        self.page = page
    
    def dashbord_elements_visibility(self):
    
        locators = [
            dashboard.time_spend_box_title,
            dashboard.my_action_box_title,
            dashboard.quicky_launch_box_title,
            dashboard.employee_on_leaves_box_title,
            dashboard.employee_distribution_box_title,
            dashboard.employee_distribution_Location_box_title
        ]
        for i in locators:
            get_element_text(self.page, i, 5000)
            
        return False
    
    def get_quick_launch_items(self):
        s = dashboard.launch_list
        i = dashboard.launch_symbole
        icons = self.page.locator(i)
        items = self.page.locator(s)

        self.page.wait_for_load_state("networkidle")

        size = items.count()

        for i in range(size):
            item = items.nth(i)
            get_element_text(self.page, item, 2000)
            icon = icons.nth(i)
            click_element(self.page, icon, 2000)
            self.page.wait_for_load_state("networkidle")
            self.page.go_back()

    def posts_box(self):

        p = dashboard.buzz_posts
        self.page.wait_for_selector(p)
        posts = self.page.locator(p)
        size = posts.count()

        for i in range(size):
            post = posts.nth(i)
            click_element(self.page, post, 5000)
            self.page.wait_for_load_state("networkidle")
            self.page.go_back()

    def to_do_list_box(self):
        l = dashboard.to_do_list
        self.page.wait_for_selector(l)
        to_dos = self.page.locator(l)
        size = to_dos.count()

        for i in range(size):
            to_do = to_dos.nth(i)
            self.page.wait_for_load_state("networkidle")
            click_element(self.page, to_do, 2000)
            self.page.go_back()

    def verify_employee_distribution_chart(self):

        # Wait until legend is visible
        self.page.wait_for_selector("ul.oxd-chart-legend li")

        legend_items = self.page.locator("ul.oxd-chart-legend li")
        count = legend_items.count()

        print(f"Legend items found: {count}")

        for i in range(count):
            item = legend_items.nth(i)

            # Name of department
            dept_name = item.locator("span.oxd-text--span").inner_text().strip()

            # Color of legend key
            color = item.locator("span.oxd-chart-legend-key").evaluate(
                "el => window.getComputedStyle(el).backgroundColor"
            )

            print(f"{i+1}. Department: {dept_name} | Color: {color}")

        return True

    def pie_chart_checking(self):
        pie_chart = "//div[@class='emp-distrib-chart']"
        self.page.wait_for_selector(pie_chart)
        chart_blocks = self.page.locator(pie_chart)
        total = chart_blocks.count()

        print("DEBUG: Total chart containers found =", total)

        for i in range(total):
            chart_locator = chart_blocks.nth(i)
            print(read_chart_legend(chart_locator))

    