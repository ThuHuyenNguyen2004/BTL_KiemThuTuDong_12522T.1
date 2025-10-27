import os
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def close_cookie_popup(driver, selector="button.closePopup", timeout=5):
    try:
        WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable(("css selector", selector))
        ).click()
        print(" Đã đóng cookie popup")
    except:
        print("Không có popup cookie")
# --- Chụp
def save_fail_screenshot(driver, name_prefix, folder="data/screenshots"):
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(folder, f"FAIL_{name_prefix}_{timestamp}.png")
    driver.save_screenshot(path)
    print(f" Đã lưu screenshot: {path}")
    return path
# --- Ghi kết quả test vào container ---
def capture_and_record(driver, status, prefix, identifier, container, row_index, actual, sheet_name, extra=None):
    screenshot_path = ""
    if status == "FAIL":
        safe_id = str(identifier or "NOID").replace("@", "_").replace(".", "_").replace(" ", "_")
        screenshot_path = save_fail_screenshot(driver, f"{prefix}_{safe_id}")
    key_name = f"results_{sheet_name}"
    if key_name not in container:
        container[key_name] = []
    container[key_name].append([row_index, actual, status, screenshot_path, extra or ""])
    return screenshot_path
