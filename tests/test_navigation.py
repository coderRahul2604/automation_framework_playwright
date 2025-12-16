from pages.navigation_page import navigation_page

def test_navigation_windows(logged_in_page):
    nav = navigation_page(logged_in_page)
    nav.navigation_windows()

def test_navigation_mobile(logged_in_page):
    nav = navigation_page(logged_in_page)
    nav.navigation_mobile()
    