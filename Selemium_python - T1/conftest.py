import os
import pytest
from selenium import webdriver
from utils.common_ui import save_fail_screenshot

@pytest.fixture(scope="function")
def driver(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        test_name = request.node.name
        screenshot_dir = os.path.join("data", "screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)
        save_fail_screenshot(driver, test_name, folder=screenshot_dir)
    driver.quit()
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
