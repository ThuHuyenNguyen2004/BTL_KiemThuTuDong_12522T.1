from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class SearchPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.search_icon = (By.CSS_SELECTOR, "div.js-header-search-desktop-icon")
        self.search_input = (By.CSS_SELECTOR, "input[type='search'], input[name='q']")
    def open_search(self):
        try:
            icon = self.wait.until(EC.element_to_be_clickable(self.search_icon))
            icon.click()
            print(" Đã mở thanh tìm kiếm.")
        except TimeoutException:
            print(" Không tìm thấy icon tìm kiếm hoặc không click được.")
        except Exception as e:
            print(f" Lỗi khi mở thanh tìm kiếm: {e}")
    def search(self, keyword):
        try:
            search_box = self.wait.until(EC.visibility_of_element_located(self.search_input))
            search_box.clear()
            keyword = "" if keyword is None else str(keyword).strip()
            if keyword == "":
                print(" Từ khóa tìm kiếm trống — bỏ qua thao tác nhập.")
                return False
            search_box.send_keys(keyword)
            search_box.send_keys(Keys.ENTER)
            print(f" Đã nhập từ khóa tìm kiếm: {keyword}")
            return True
        except TimeoutException:
            print(" Không tìm thấy ô nhập tìm kiếm.")
            return False
        except NoSuchElementException:
            print(" Không có phần tử input tìm kiếm trong DOM.")
            return False
        except Exception as e:
            print(f" Lỗi khi thực hiện tìm kiếm: {e}")
            return False
