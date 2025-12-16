from pages.bashboard_page import dashboard_page

def test_dashboard_visible(logged_in_page):
    dashboard = dashboard_page(logged_in_page)
    dashboard.dashbord_elements_visibility()

def test_dashboard_quick_launch(logged_in_page):
    dashboard = dashboard_page(logged_in_page)
    dashboard.get_quick_launch_items()

def test_dashboard_posts(logged_in_page):
    dashboard = dashboard_page(logged_in_page)
    dashboard.posts_box()

def test_dashboard_to_do_list(logged_in_page):
    dashboard = dashboard_page(logged_in_page)
    dashboard.to_do_list_box()

def test_dashboard_pie_chart(logged_in_page):
    dashboard = dashboard_page(logged_in_page)
    dashboard.pie_chart_checking()


