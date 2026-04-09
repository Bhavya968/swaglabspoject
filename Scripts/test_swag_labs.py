from POM.swag_labs_login_page import Swag_Labs_login_page
from generic_utilities.sauce_demo import read_data_excel
from time import sleep
username,password=read_data_excel()
def test_execution(setup):
    swag_page=Swag_Labs_login_page(setup)
    swag_page.user_name(username)
    sleep(2)
    swag_page.password(password)
    sleep(2)
    swag_page.login_button()
    sleep(2)