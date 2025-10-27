import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pytest
from selenium.common.exceptions import TimeoutException
from utils.excel_utils import read_test_data, write_results_inline
from utils.common_ui import close_cookie_popup, capture_and_record
from pages.quenMK_page import QuenMKPage

test_data, ids, rows = read_test_data("data/test_data.xlsx", "QuenMK_TC")
@pytest.mark.parametrize("email,expected,row_index", test_data, ids=ids)
def test_quenmk(driver, email, expected, row_index):
    driver.get("https://www.charleskeith.vn/vn")
    close_cookie_popup(driver)
    quenmk_page = QuenMKPage(driver)
    quenmk_page.open_login_form()
    quenmk_page.open_quenmk_form()
    quenmk_page.enter_email(email)
    quenmk_page.click_reset()
    actual = ""
    try:
        error_msg = quenmk_page.get_error_message()
        success_msg = quenmk_page.get_success_message()
        actual = error_msg or success_msg or "Không có thông báo hiển thị"
    except TimeoutException:
        actual = "Trang không phản hồi hoặc không hiển thị kết quả"
    except Exception as e:
        actual = f"Lỗi khi kiểm tra kết quả: {e}"
    actual = actual.replace("\n", " ").replace("  ", " ").strip()
    status = "PASS" if expected.lower() in actual.lower() else "FAIL"
    # --- Screenshot khi FAIL + Ghi kết quả ---
    capture_and_record(driver, status, "QMK", email, globals(), row_index, actual, "QuenMK_TC")
def teardown_module(module):
    key = "results_QuenMK_TC"
    if key in globals():
        write_results_inline("data/test_data.xlsx", "QuenMK_TC", globals()[key])
