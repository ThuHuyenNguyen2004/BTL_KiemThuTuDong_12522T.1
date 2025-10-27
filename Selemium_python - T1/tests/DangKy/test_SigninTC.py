import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pytest
import uuid
from datetime import datetime
from utils.excel_utils import read_test_data, write_results_inline
from utils.common_ui import close_cookie_popup, capture_and_record
from pages.signin_page import SignInPage

#  tạo email ngẫu nhiên ---
def generate_unique_email(base_email):
    if not base_email or "@" not in base_email:
        return base_email
    prefix, domain = base_email.split("@")
    unique_id = uuid.uuid4().hex[:4]   
    return f"{prefix}{unique_id}@{domain}"
test_data, ids, rows = read_test_data("data/test_data.xlsx", "DangKy_TC")
@pytest.mark.parametrize("username,password,year,month,day,phone,bst,dy,expected,row_index", test_data, ids=ids)
def test_signin(driver, username, password, year, month, day, phone, bst, dy, expected, row_index):
    driver.get("https://www.charleskeith.vn/vn/create-account")
    close_cookie_popup(driver)
    signin_page = SignInPage(driver)
    # --- Sinh email duy nhất ---
    email_used = generate_unique_email(username)
    signin_page.enter_username(email_used)
    signin_page.enter_password(password)
    signin_page.enter_year(year)
    signin_page.enter_month(month)
    signin_page.enter_day(day)
    signin_page.enter_phone(phone)
    if str(bst).strip().upper() == "TRUE":
        signin_page.check_BST()
    if str(dy).strip().upper() == "TRUE":
        signin_page.check_DY()
    signin_page.click_create_account()
    # --- Kiểm tra kết quả ---
    actual_items = signin_page.is_signin_success()
    if actual_items:
        actual = ", ".join(actual_items)
        status = "PASS" if any(expected.lower() in item.lower() for item in actual_items) else "FAIL"
    else:
        actual = signin_page.error_messages()
        status = "PASS" if expected.lower() in actual.lower() else "FAIL"
   # --- Screenshot khi FAIL + Ghi kết quả ---
    capture_and_record(driver, status, "SIGNIN", email_used, globals(), row_index, actual, "DangKy_TC")
    # --- Lưu kết quả để ghi ra Excel ---
def teardown_module(module):
    key_name = "results_DangKy_TC"
    if key_name in globals():
        write_results_inline("data/test_data.xlsx", "DangKy_TC", globals()[key_name])