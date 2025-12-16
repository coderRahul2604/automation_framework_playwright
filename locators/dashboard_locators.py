class dashboard:

    time_spend_box_title = "//p[normalize-space()='Time at Work']"
    user_name = "//p[@class='oxd-text oxd-text--p orangehrm-attendance-card-state']"
    punch_out_btn = "//button[contains(@type,'button')]//i[contains(@class,'oxd-icon bi-stopwatch')]"
    time_spend_box = "//div[@class='oxd-sheet oxd-sheet--rounded oxd-sheet--white orangehrm-dashboard-widget'][1]"
    punch_out_time = "//div[@class='oxd-time-input']"
    my_action_box_title = "//p[contains(@class,'oxd-text oxd-text--p') and contains(normalize-space(), 'My Action')]"
    
    to_do_list = "//div[@class='orangehrm-todo-list-item']"

    quicky_launch_box_title = "//p[contains(normalize-space(), 'Quick Launch')]"
    quicky_launch_box = "//div[@class='oxd-grid-3 orangehrm-quick-launch']"

    launch_list = "//p[@class='oxd-text oxd-text--p --text']"
    launch_symbole = "//button[@class='oxd-icon-button orangehrm-quick-launch-icon']"

    buzz_posts = "//div[@class='orangehrm-buzz-widget-header-text']"

    employee_on_leaves_box_title = "//p[contains(normalize-space(), 'Employees on Leave Today')]"

    employee_distribution_box_title = "//p[contains(normalize-space(), 'Employee Distribution by Sub Unit')]"

    emp_dist_chart = "//div[@class='oxd-pie-chart'][1]"

    employee_distribution_Location_box_title = "//p[contains(normalize-space(), 'Employee Distribution by Location')]"

    emp_dist_loction_chart = "//div[@class='oxd-pie-chart'][2]"
