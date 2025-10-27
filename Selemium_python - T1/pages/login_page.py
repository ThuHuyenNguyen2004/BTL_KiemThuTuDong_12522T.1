from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.login_link = (By.CSS_SELECTOR, "a.js-header_login-link.header_login-link[title='Account menu']")
        self.email_field = (By.CSS_SELECTOR, "input[name='loginEmail']")
        self.password_field = (By.CSS_SELECTOR, "input[name='loginPassword']")
        self.login_button = (By.CSS_SELECTOR, "button[test-login-button], button[name='login'], button[type='submit']")
        self.account_menu_items = (By.CSS_SELECTOR, ".account_menu_modal-item span")
        self.close_account_panel_btn = (By.CSS_SELECTOR, "button.js-account-menu-modal-close")
    def open_login_form(self):
        try:
            link = self.wait.until(EC.element_to_be_clickable(self.login_link))
            self.driver.execute_script("arguments[0].click();", link)
            print("Đã mở form đăng nhập.")
            time.sleep(1)
        except Exception as e:
            print(f"Không mở được form đăng nhập: {e}")
    def enter_username(self, username):
        try:
            field = self.wait.until(EC.visibility_of_element_located(self.email_field))
            field.clear()
            field.send_keys(username)
            print(f"Nhập email: {username}")
        except TimeoutException:
            print("Không tìm thấy trường email để nhập.")
        except Exception as e:
            print(f"Lỗi khi nhập email: {e}")
    def enter_password(self, password):
        try:
            field = self.wait.until(EC.visibility_of_element_located(self.password_field))
            field.clear()
            field.send_keys(password)
            print("Đã nhập mật khẩu.")
        except TimeoutException:
            print("Không tìm thấy trường mật khẩu để nhập.")
        except Exception as e:
            print(f"Lỗi khi nhập mật khẩu: {e}")
    def click_login(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.login_button))
            self.driver.execute_script("arguments[0].click();", btn)
            print("Đã click nút đăng nhập.")
        except Exception as e:
            print(f"Không click được nút đăng nhập: {e}")

    # --- Kiểm tra đăng nhập thành công ---
    def is_login_success(self):
        try:
            items = self.wait.until(EC.presence_of_all_elements_located(self.account_menu_items))
            texts = [i.text.strip() for i in items if i.text.strip()]
            if texts:
                print("Đăng nhập thành công.")
                return texts
            else:
                return []
        except TimeoutException:
            print("Không phát hiện được menu tài khoản sau đăng nhập.")
            return []
    def close_account_panel(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.close_account_panel_btn))
            self.driver.execute_script("arguments[0].click();", btn)
            print("Đã đóng panel tài khoản sau khi đăng nhập.")
        except TimeoutException:
            print("Không có panel tài khoản cần đóng.")
        except Exception as e:
            print(f"Lỗi khi đóng panel tài khoản: {e}")
    def error_messages(self):
        selectors = [
            ".invalid-feedback",
            ".form-error",
            ".alert-danger",
            ".error-msg",
            ".help-block"
        ]
        for css in selectors:
            try:
                err = self.driver.find_element(By.CSS_SELECTOR, css)
                text = err.text.strip()
                if text:
                    return text
            except NoSuchElementException:
                continue
        return ""
