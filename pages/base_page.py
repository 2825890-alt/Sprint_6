from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.base_page_locators import BasePageLocators
from utils.config import DEFAULT_WAIT_TIME


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def _format_locator(locator, **kwargs):
        by, value = locator
        return by, value.format(**kwargs)

    def find_visible_element(self, locator, timeout=DEFAULT_WAIT_TIME):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    def find_clickable_element(self, locator, timeout=DEFAULT_WAIT_TIME):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        )

    def click_element(self, locator, timeout=DEFAULT_WAIT_TIME):
        self.find_clickable_element(locator, timeout).click()

    def send_text_to_element(self, locator, text, timeout=DEFAULT_WAIT_TIME):
        element = self.find_clickable_element(locator, timeout)
        element.send_keys(text)

    def get_element_text(self, locator, timeout=DEFAULT_WAIT_TIME):
        return self.find_visible_element(locator, timeout).text

    def close_cookie_banner(self):
        """Закрывает куки-баннер, если показан (иначе он перекрывает элементы внизу страницы)."""
        try:
            self.click_element(BasePageLocators.COOKIE_BANNER_BUTTON, timeout=3)
        except TimeoutException:
            pass
