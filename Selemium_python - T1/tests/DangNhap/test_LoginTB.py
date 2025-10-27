import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pytest
from selenium.common.exceptions import TimeoutException
from utils.excel_utils import read_test_data, write_results_inline
from utils.common_ui import close_cookie_popup, capture_and_record
from pages.login_page import LoginPage
test_data, ids, rows = read_test_data("data/test_data.xlsx", "DangNhap_TB")

@pytest.mark.parametrize("username,password,expected,row_index", test_data, ids=ids)
def test_login_tb(driver, username, password, expected, row_index):
    driver.get("https://www.charleskeith.vn/vn")
    close_cookie_popup(driver)
    login_page = LoginPage(driver)
    login_page.open_login_form()
    if username is not None:
        login_page.enter_username(username)
    if password is not None:
        login_page.enter_password(password)
    login_page.click_login()
    actual = ""
    try:
        actual_items = login_page.is_login_success()
        if actual_items:
            actual = ", ".join(actual_items).strip()
        else:
            actual = login_page.error_messages().strip() or "Không có thông báo hiển thị"
    except TimeoutException:
        actual = "Trang không phản hồi hoặc không hiển thị kết quả"
    except Exception as e:
        actual = f"Lỗi khi kiểm tra kết quả: {e}"
    actual = actual.replace("\n", " ").replace("  ", " ").strip()
    status = "PASS" if expected.lower() in actual.lower() else "FAIL"
    # --- Screenshot khi FAIL + Ghi kết quả ---
    capture_and_record(driver, status, "LOGIN", username, globals(), row_index, actual, "DangNhap_TB")
def teardown_module(module):
    key_name = "results_DangNhap_TB"
    if key_name in globals():
        write_results_inline("data/test_data.xlsx", "DangNhap_TB", globals()[key_name])
