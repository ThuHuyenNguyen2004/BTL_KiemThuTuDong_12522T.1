import sys, os, time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
import pytest
from selenium.common.exceptions import TimeoutException
from utils.excel_utils import read_test_data, write_results_inline
from utils.common_ui import close_cookie_popup, capture_and_record
from pages.login_page import LoginPage
from pages.add_to_cart_page import AddToCartPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

test_data, ids, rows = read_test_data("data/test_data.xlsx", "ThemGioHang_TC")
@pytest.mark.parametrize("keyword,color_code,size_index,expected,row_index", test_data, ids=ids)
def test_add_to_cart(driver, keyword, color_code, size_index, expected, row_index):
    driver.get("https://www.charleskeith.vn/vn")
    close_cookie_popup(driver)
    login = LoginPage(driver)
    login.open_login_form()
    login.enter_username("thuhuyen.gio@gmail.com")    
    login.enter_password("Thuhuyen@3112")             
    login.click_login()
    if not login.is_login_success():
        actual = "Đăng nhập thất bại"
        capture_and_record(driver, "FAIL", "LOGIN", keyword, globals(), row_index, actual, "ThemGioHang_TC")
        return
    login.close_account_panel()
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.js-header-search-desktop-icon"))
        )
    except TimeoutException:
        print("Không tìm thấy icon tìm kiếm sau khi đăng nhập.")
        actual = "Không tìm thấy thanh tìm kiếm sau đăng nhập"
        capture_and_record(driver, "FAIL", "AFTER_LOGIN", keyword, globals(), row_index, actual, "ThemGioHang_TC")
        return
    page = AddToCartPage(driver)
    page.search_and_select_first_product(keyword)
    try:
        page.select_color_and_size(color_code=color_code, size_index=size_index)
    except Exception as e:
        actual = f"Hết hàng - không thể chọn size: {e}"
        print(actual)
        capture_and_record(driver, "FAIL", "ADD_TO_CART", keyword, globals(), row_index, actual, "ThemGioHang_TC")
        return
    if page.is_out_of_stock():
        actual = "Hết hàng"
        capture_and_record(driver, "FAIL", "ADD_TO_CART", keyword, globals(), row_index, actual, "ThemGioHang_TC")
        return
    page.click_add_to_cart()
    time.sleep(2)  
    popup_text = page.get_popup_button_text()
    if popup_text:
        actual = popup_text
        status = "PASS" if expected.lower() in popup_text.lower() else "FAIL"
    elif page.is_notify_me_popup():
        actual = "Thông báo cho tôi khi có hàng"
        status = "FAIL"
    else:
        actual = "Không hiển thị popup sau khi thêm"
        status = "FAIL"
    capture_and_record(driver, status, "ADD_TO_CART", keyword, globals(), row_index, actual, "ThemGioHang_TC")
def teardown_module(module):
    key_name = "results_ThemGioHang_TC"
    if key_name in globals():
        write_results_inline("data/test_data.xlsx", "ThemGioHang_TC", globals()[key_name])
