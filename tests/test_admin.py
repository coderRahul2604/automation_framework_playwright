from pages.admin_page import admin_page

def test_user_search(logged_in_page):
    url="https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers"
    actions = [
        {"type": "click", "locator": {"role": "textbox", "nth": 1}},
        # {"type": "fill", "locator": {"role": "textbox", "nth": 1}, "value": "abc"},
        {"type": "click", "locator": {"css": "div", "filter_text": r"^-- Select --$"}, "nth": 2},
        {"type": "click", "locator": {"role": "option", "name": "Admin"}},
        # {"type": "click", "locator": {"role": "textbox", "name": "Type for hints..."}},
        # {"type": "fill", "locator": {"role": "textbox", "name": "Type for hints..."}, "value": "r"},
        # {"type": "click", "locator": {"text": "Rodriguez -|{}?%'@!]"}},
        {"type": "click", "locator": {"text": "-- Select --"}},
        {"type": "click", "locator": {"role": "option", "name": "Enabled"}},
        {"type": "click", "locator": {"role": "button", "name": "Search"}},
        {"type": "click", "locator": {"role": "button", "name": "Reset"}},
    ]

    admin = admin_page(logged_in_page, url)
    admin.search_user(actions)