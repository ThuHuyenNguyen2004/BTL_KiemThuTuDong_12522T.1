from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class AddToCartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)
        self.icon_search_candidates = [
            (By.CSS_SELECTOR, "div.js-header-search-desktop-icon"),
            (By.CSS_SELECTOR, "button.search-toggle"),
            (By.CSS_SELECTOR, "[data-action='open-search']"),
            (By.CSS_SELECTOR, ".header_search-icon, button.header_search-icon"),
        ]
        self.input_search_candidates = [
            (By.CSS_SELECTOR, "input[type='search']"),
            (By.CSS_SELECTOR, "input[name='q']"),
            (By.CSS_SELECTOR, "input.search-input, #search-input"),
        ]
        self.search_results = (By.CSS_SELECTOR, "div.product-tile")
        self.color_tpl = "span[data-attr-value='{}']"
        self.size_options = (By.CSS_SELECTOR, "span.js-swatch-value.js-sizes.swatch-rectangle.selectable")
        self.btn_add_to_cart_candidates = [
            (By.CSS_SELECTOR, "button.js-pdp-add-to-cart.js-pdp-add-to-cart-main"),
            (By.CSS_SELECTOR, "button.add-to-cart, button.adding_to_cart-btn"),
            (By.CSS_SELECTOR, "button[data-available='true']"),
        ]
        self.popup_success = (By.CSS_SELECTOR, ".add-to-bag-popup, .cart_confirmation_modal")
        self.view_cart_btn = (By.CSS_SELECTOR, "a.btn.btn-dark.cart_confirmation_modal-btn")
        self.notify_me_title = (By.XPATH, "//h2[contains(.,'Thông báo cho tôi khi có hàng')]")
        self.out_of_stock_badge = (
            By.CSS_SELECTOR,
            "span.badge.pdp-availability_badge.badge-custom_danger.d-block",
        )
        self.popup_checkout_btn = (
            By.XPATH,
            "//a[contains(text(),'Xem giỏ hàng') or contains(text(),'Thanh toán')]"
        )
    def _click_first_available(self, locators):
        for how, sel in locators:
            try:
                elem = self.wait.until(EC.element_to_be_clickable((how, sel)))
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", elem)
                self.driver.execute_script("arguments[0].click();", elem)
                return True
            except Exception:
                continue
        return False
    def _get_first_visible(self, locators):
        for how, sel in locators:
            try:
                elem = self.wait.until(EC.visibility_of_element_located((how, sel)))
                if elem.is_displayed():
                    return elem
            except Exception:
                continue
        raise TimeoutException("Không tìm thấy input search")
    def search_and_select_first_product(self, keyword):
        print(f"Search keyword: {keyword}")
        self._click_first_available(self.icon_search_candidates)
        box = self._get_first_visible(self.input_search_candidates)
        box.clear()
        box.send_keys(keyword)
        box.send_keys(Keys.ENTER)
        try:
            self.wait.until(lambda d: "search" in d.current_url or "q=" in d.current_url)
        except TimeoutException:
            print("Không thấy URL search, thử tiếp...")
        try:
            self.wait.until(EC.presence_of_all_elements_located(self.search_results))
        except TimeoutException:
            raise TimeoutException("Không tìm thấy danh sách sản phẩm trên trang search.")
        try:
            first_product = self.wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "div.product-tile a.full-pdp-link.js-full-pdp-link")
                )
            )
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", first_product)
            self.driver.execute_script("arguments[0].click();", first_product)
            print("Đã click sản phẩm đầu tiên thành công.")
        except Exception as e:
            raise TimeoutException(f"Lỗi khi click sản phẩm đầu tiên: {e}")
    def select_color_and_size(self, color_code=None, size_index=0):
        if color_code:
            try:
                color_el = self.wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, self.color_tpl.format(color_code)))
                )
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", color_el)
                color_el.click()
                print(f"Đã chọn màu: {color_code}")
            except TimeoutException:
                print(f"Không tìm thấy mã màu {color_code}, bỏ qua chọn màu.")
        size_els = self.driver.find_elements(*self.size_options)
        if not size_els:
            raise Exception("Hết hàng - không thể chọn size (không có size nào trên trang)")
        # --- Gỡ chọn mặc định ---
        self.driver.execute_script("""
            document.querySelectorAll('span.swatch-rectangle.selected')
                .forEach(el => el.classList.remove('selected'));
        """)
        # --- Kiểm tra index hợp lệ ---
        if size_index >= len(size_els):
            size_text = str(size_index)
            msg = f" {size_text}"
            raise Exception(msg)
        # --- Lấy phần tử size ---
        target = size_els[size_index]
        size_text = target.text.strip() or target.get_attribute("data-attr-value") or str(size_index)
        cls = (target.get_attribute("class") or "").lower()
        # --- Kiểm tra hết hàng ---
        if "disabled" in cls or "soldout" in cls or "out-of-stock" in cls:
            msg = f" {size_text}"
            raise Exception(msg)
        # --- Thực hiện click ---
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", target)
            target.click()
            print(f"Đã chọn size: {size_text}")
        except Exception:
            msg = f" {size_text}"
            raise Exception(msg)
        # --- Kiểm tra sau khi click ---
        cls_after = (target.get_attribute("class") or "").lower()
        if "selected" in cls_after:
            print(f"Size {size_text} đã được chọn xác nhận trên trang.")
        else:
            msg = f" {size_text}"
            raise Exception(msg)

    def is_out_of_stock(self):
        try:
            if self.driver.find_element(*self.out_of_stock_badge).is_displayed():
                print(" Sản phẩm hết hàng (badge).")
                return True
        except Exception:
            pass
        try:
            if self.driver.find_element(*self.notify_me_title).is_displayed():
                print("Sản phẩm hết hàng (popup notify).")
                return True
        except Exception:
            pass
        return False
    def click_add_to_cart(self):
        try:
            self._click_first_available(self.btn_add_to_cart_candidates)
            print(" Click 'Thêm vào giỏ hàng'.")
        except Exception as e:
            raise TimeoutException(f"Không click được 'Thêm vào giỏ hàng': {e}")
    def get_popup_button_text(self):
        try:
            btn = self.wait.until(EC.visibility_of_element_located(self.popup_checkout_btn))
            txt = btn.text.strip()
            print(f" Popup hiển thị: {txt}")
            return txt
        except TimeoutException:
            print("Không thấy popup 'Xem giỏ hàng & Thanh toán'")
            return None
