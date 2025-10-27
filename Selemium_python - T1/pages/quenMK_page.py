from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
class QuenMKPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.login_icon = (By.CSS_SELECTOR, "a[test-login-link]")
        self.quenmk_link = (By.CSS_SELECTOR, "a.forgot_password-link")
        self.email_field = (By.ID, "reset-password-email")
        self.reset_button = (By.ID, "submitEmailButton")
        self.confirmation_message = (By.CSS_SELECTOR, "h4.request_password-title")
        self.error_message = (By.CSS_SELECTOR, ".invalid-feedback, .form-error, .alert-danger")
    def open_login_form(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.login_icon))
            btn.click()
        except TimeoutException:
            print("Không tìm thấy hoặc không click được icon Login.")
    def open_quenmk_form(self):
        try:
            link = self.wait.until(EC.element_to_be_clickable(self.quenmk_link))
            link.click()
        except TimeoutException:
            print(" Không tìm thấy link 'Quên mật khẩu' hoặc không click được.")
    def enter_email(self, email):
        try:
            field = self.wait.until(EC.visibility_of_element_located(self.email_field))
            field.clear()
            email = "" if email is None else str(email).strip()
            if email == "":
                print(" Trường email trống — bỏ qua nhập giá trị.")
                return
            field.send_keys(email)
        except TimeoutException:
            print(" Không tìm thấy trường email trong form.")
        except Exception as e:
            print(f" Lỗi khi nhập email: {e}")
    def click_reset(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.reset_button))
            btn.click()
            return True
        except TimeoutException:
            print(" Nút 'Đặt lại mật khẩu' không khả dụng hoặc không tồn tại.")
            return False
        except Exception as e:
            print(f" Lỗi khi click nút Reset: {e}")
            return False
    def get_error_message(self):
        try:
            errors = self.wait.until(EC.presence_of_all_elements_located(self.error_message))
            for e in errors:
                text = e.text.strip()
                if text:
                    return text
            return ""
        except TimeoutException:
            return ""
        except Exception as e:
            print(f" Lỗi khi lấy error message: {e}")
            return ""
    def get_success_message(self):
        try:
            self.wait.until(
                EC.text_to_be_present_in_element(
                    (
                        By.CSS_SELECTOR,
                        "h4.modal-title.js-request_password-title.request_password-title",
                    ),
                    "ĐẶT LẠI MẬT KHẨU CỦA BẠN",
                )
            )
            title = self.driver.find_element(
                By.CSS_SELECTOR, "h4.modal-title.js-request_password-title.request_password-title"
            )
            return title.text.strip()
        except (TimeoutException, NoSuchElementException):
            return ""
        except Exception as e:
            print(f"Lỗi khi lấy success message: {e}")
            return ""
