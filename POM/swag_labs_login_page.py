from object_repository.Swag_Labs_locators import Swag_Labs_locator
swag=Swag_Labs_locator()
class Swag_Labs_login_page():
    def __init__(self,driver):
        self.driver=driver
    def user_name(self,user_name):
        self.driver.find_element(*swag.user_name).send_keys(user_name)

    def password(self,password):
        self.driver.find_element(*swag.password).send_keys(password)

    def login_button(self):
        self.driver.find_element(*swag.login_button).click()