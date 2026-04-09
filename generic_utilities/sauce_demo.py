from xlrd import *
def read_data_excel():
    wb=open_workbook("C:\\Users\\admin\\PycharmProjects\\PythonProject\\Page_Object_Model_Execrise\\generic_utilities\\sauce_demo_data.xlsx")
    sheet=wb.sheet_by_name('Sheet1')
    row=sheet.row_values(1)
    username=row[0]
    password=row[1]
    return username,password


# O/P: C:\Users\admin\AppData\Local\Microsoft\WindowsApps\python3.12.exe "C:/Program Files/JetBrains/PyCharm 2025.3.3/plugins/python-ce/helpers/pycharm/_jb_pytest_runner.py" --path C:\Users\admin\PycharmProjects\PythonProject\Page_Object_Model_Execrise\Scripts\test_swag_labs.py
# Testing started at 19:53 ...
# Launching pytest with arguments C:\Users\admin\PycharmProjects\PythonProject\Page_Object_Model_Execrise\Scripts\test_swag_labs.py --no-header --no-summary -q in C:\Users\admin\PycharmProjects\PythonProject\Page_Object_Model_Execrise
#
# ============================= test session starts =============================
# collecting ... collected 1 item
#
# Scripts/test_swag_labs.py::test_execution
#
# ============================= 1 passed in 12.90s ==============================
# PASSED                         [100%]
# Process finished with exit code 0