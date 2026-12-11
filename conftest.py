import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.config import BASE_URL


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """Сохраняет отчёт о прогоне, чтобы фикстура могла узнать о падении теста."""
    report = yield
    setattr(item, f"rep_{report.when}", report)
    return report


@pytest.fixture
def driver(request):
    options = Options()
    options.add_argument("--window-size=1920,1080")
    chrome_driver = webdriver.Chrome(options=options)
    chrome_driver.get(BASE_URL)
    yield chrome_driver
    if getattr(request.node, "rep_call", None) and request.node.rep_call.failed:
        allure.attach(
            chrome_driver.get_screenshot_as_png(),
            name="screenshot_on_failure",
            attachment_type=allure.attachment_type.PNG,
        )
    chrome_driver.quit()
