
class admin_locator:

    # ---------System User Searchs----------
    user_name_input = "label[text()='Username']/parent::*/following-sibling::*//input"
    user_role = "label[text()='User Role']/parent::*/following-sibling::*//div[@class='oxd-select-text-input']"
    emp_name = "input[@placeholder='Type for hints...']"
    status = "label[text()='Status']/parent::*/following-sibling::*//div[@class='oxd-select-text-input']"
    reset_btn = "button[normalize-space()='Reset']"
    submit_btn = "button[normalize-space()='Search']"
    add_btn = "button[normalize-space()='Add']"
    no_of_records = "span[@class='oxd-text oxd-text--span']"


    # ---------add user--------

    add_user_role=  "label[text()='User Role']/parent::*/following-sibling::*//div[@class='oxd-select-text-input']"
    add_emp_name =  "label[text()='Employee Name']/parent::*/following-sibling::*//input"
    add_status =   "label[text()='Status']/parent::*/following-sibling::*//div[contains(@class,'oxd-select-text')]"
    add_username =   "label[text()='Username']/parent::*/following-sibling::*//input"
    add_password =   "label[text()='Password']/parent::*/following-sibling::*//input"
    add_password_confirm =   "label[text()='Confirm Password']/parent::*/following-sibling::*//input"
    add_cancel =   "button[normalize-space()='Cancel']"
    add_save =   "button[normalize-space()='Save']"

    message = "div[@class='oxd-toast-container oxd-toast-container--bottom']"