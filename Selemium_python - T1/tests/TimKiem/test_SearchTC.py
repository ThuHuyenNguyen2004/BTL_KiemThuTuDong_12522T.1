import os
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utils.excel_utils import read_test_data, write_results_inline
from utils.common_ui import close_cookie_popup, capture_and_record
from pages.search_page import SearchPage

test_data, ids, rows = read_test_data("data/test_data.xlsx", "TimKiem_TC")
@pytest.mark.parametrize("keyword,expected,row_index", test_data, ids=ids)
def test_search(driver, keyword, expected, row_index):
    driver.get("https://www.charleskeith.vn/vn")
    close_cookie_popup(driver)
    search_page = SearchPage(driver)
    search_page.open_search()
    search_page.search(keyword)
    actual = ""
    try:
        result_elem = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search-result-title, .breadcrumb, .search-results"))
        )
        actual = result_elem.text.strip()
    except TimeoutException:
        try:
            main_elem = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "main"))
            )
            text = main_elem.text.strip()
            if "KHÔNG TÌM" in text.upper():
                actual = "KHÔNG TÌM ĐƯỢC KẾT QUẢ"
            elif "TÌM KIẾM CHO" in text.upper():
                actual = text.split("\n")[0]
            else:
                actual = text[:150] or "Không có kết quả hiển thị"
        except Exception as e:
            actual = f"Lỗi đọc nội dung: {e}"
    actual = (
        actual.replace("Trang Chủ", "")
              .replace("|", "")
              .strip()
    )
    status = "PASS" if expected.lower() in actual.lower() else "FAIL"
    capture_and_record(driver, status, "TK", keyword, globals(), row_index, actual, "TimKiem_TC")
def teardown_module(module):
    key_name = "results_TimKiem_TC"
    if key_name in globals():
        write_results_inline("data/test_data.xlsx", "TimKiem_TC", globals()[key_name])
