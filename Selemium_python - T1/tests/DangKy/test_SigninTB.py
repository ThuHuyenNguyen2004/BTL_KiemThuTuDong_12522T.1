import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pytest
from selenium.common.exceptions import TimeoutException
from utils.excel_utils import read_test_data, write_results_inline
from utils.common_ui import close_cookie_popup, capture_and_record
from pages.signin_page import SignInPage

test_data, ids, rows = read_test_data("data/test_data.xlsx", "DangKy_TB")
@pytest.mark.parametrize(
    "username,password,year,month,day,phone,bst,dy,expected,row_index",
    test_data,
    ids=ids,
)
def test_signin(driver, username, password, year, month, day, phone, bst, dy, expected, row_index):
    driver.get("https://www.charleskeith.vn/vn/create-account")
    close_cookie_popup(driver)
    signin_page = SignInPage(driver)
    try:
        if username is not None:
            signin_page.enter_username(username)
        if password is not None:
            signin_page.enter_password(password)
        if year:
            signin_page.enter_year(year)
        if month:
            signin_page.enter_month(month)
        if day:
            signin_page.enter_day(day)
        if phone:
            signin_page.enter_phone(phone)
        if str(bst).strip().upper() == "TRUE":
            signin_page.check_BST()
        if str(dy).strip().upper() == "TRUE":
            signin_page.check_DY()
        signin_page.click_create_account()
        actual_items = signin_page.is_signin_success()
        if actual_items:
            actual = ", ".join(actual_items).strip()
        else:
            actual = signin_page.error_messages().strip() or "Không có thông báo hiển thị"
    except TimeoutException:
        actual = "Trang không phản hồi hoặc không hiển thị kết quả"
    except Exception as e:
        actual = f"Lỗi khi chạy test: {e}"
    actual = actual.replace("\n", " ").replace("  ", " ").strip()
    status = "PASS" if expected.lower() in actual.lower() else "FAIL"
    # --- Screenshot khi FAIL + Ghi kết quả ---
    capture_and_record(driver, status, "SIGNIN_TB", username, globals(), row_index, actual, "DangKy_TB")
def teardown_module(module):
    key_name = "results_DangKy_TB"
    if key_name in globals():
        write_results_inline("data/test_data.xlsx", "DangKy_TB", globals()[key_name])
