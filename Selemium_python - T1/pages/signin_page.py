from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException

class SignInPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.signin_link = (By.CSS_SELECTOR, "a[test-signin-link]")
        self.email_field = (By.ID, "registration-form-email")
        self.password_field = (By.ID, "registration-form-password")
        self.combobox_year = (By.ID, "birthYear")
        self.combobox_month = (By.ID, "birthMonth")
        self.combobox_day = (By.ID, "birthDay")
        self.phone_field = (By.CSS_SELECTOR, "input[name='dwfrm_profile_registration_phone']")
        self.checkbox_BST = (By.CSS_SELECTOR, "label[for='add-to-email-list']")
        self.checkbox_DY = (By.CSS_SELECTOR, "label[for='agree-with-terms']")
        self.create_account_button = (By.CSS_SELECTOR, "button.registration-create_account-button")
        self.banner_title = (By.CSS_SELECTOR, "h1.homepage-banner-slider1.homepage_2023_banner-hero_title")
    def open_signin_form(self):
        try:
            icon = self.wait.until(EC.element_to_be_clickable(self.signin_link))
            icon.click()
            print("Đã mở form đăng ký")
        except TimeoutException:
            print("Không thể mở form đăng ký")
    def enter_username(self, username):
        try:
            field = self.wait.until(EC.visibility_of_element_located(self.email_field))
            field.clear()
            if username and str(username).strip():
                field.send_keys(str(username).strip())
            else:
                print("Email trống - bỏ qua nhập.")
        except TimeoutException:
            print("Không tìm thấy ô nhập email.")
    def enter_password(self, password):
        try:
            field = self.wait.until(EC.visibility_of_element_located(self.password_field))
            field.clear()
            if password and str(password).strip():
                field.send_keys(str(password).strip())
            else:
                print("Mật khẩu trống - bỏ qua nhập.")
        except TimeoutException:
            print("Không tìm thấy ô nhập mật khẩu.")
    def enter_year(self, year):
        try:
            if year and str(year).strip():
                select = Select(self.wait.until(EC.visibility_of_element_located(self.combobox_year)))
                select.select_by_visible_text(str(year).strip())
        except TimeoutException:
            print("Không tìm thấy combobox năm hoặc giá trị không tồn tại.")
    def enter_month(self, month):
        try:
            if month and str(month).strip():
                select = Select(self.wait.until(EC.visibility_of_element_located(self.combobox_month)))
                select.select_by_visible_text(str(month).strip())
        except TimeoutException:
            print("Không tìm thấy combobox tháng hoặc giá trị không tồn tại.")
    def enter_day(self, day):
        try:
            if day and str(day).strip():
                select = Select(self.wait.until(EC.visibility_of_element_located(self.combobox_day)))
                select.select_by_visible_text(str(day).strip())
        except TimeoutException:
            print("Không tìm thấy combobox ngày hoặc giá trị không tồn tại.")
    def enter_phone(self, phone):
        try:
            field = self.wait.until(EC.visibility_of_element_located(self.phone_field))
            field.clear()
            if phone and str(phone).strip():
                field.send_keys(str(phone).strip())
            else:
                print("Số điện thoại trống - bỏ qua nhập.")
        except TimeoutException:
            print("Không tìm thấy ô nhập số điện thoại.")
    def check_BST(self):
        try:
            box = self.wait.until(EC.element_to_be_clickable(self.checkbox_BST))
            box.click()
        except TimeoutException:
            print("Không tìm thấy checkbox BST.")
    def check_DY(self):
        try:
            box = self.wait.until(EC.element_to_be_clickable(self.checkbox_DY))
            box.click()
        except TimeoutException:
            print("Không tìm thấy checkbox Đồng ý điều khoản.")
    def click_create_account(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.create_account_button))
            btn.click()
        except TimeoutException:
            print("Không tìm thấy nút 'Tạo tài khoản'.")
    def is_signin_success(self):
        try:
            banner = self.wait.until(EC.presence_of_element_located(self.banner_title))
            if banner and banner.text.strip():
                return [banner.text.strip()]
            return []
        except TimeoutException:
            return []
    def error_messages(self):
        try:
            errors = self.driver.find_elements(By.CSS_SELECTOR, ".invalid-feedback, .form-error, .alert-danger")
            messages = [err.text.strip() for err in errors if err.text.strip()]
            return " | ".join(messages)
        except NoSuchElementException:
            return ""
