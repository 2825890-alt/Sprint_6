from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.base_page_locators import BasePageLocators
from utils.config import DEFAULT_WAIT_TIME


class BasePage:
    # Вся работа с webdriver и WebDriverWait инкапсулирована в BasePage:
    # классы страниц переиспользуют эти методы через наследование и не
    # обращаются к driver напрямую; тесты работают только с объектами страниц.

    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def _format_locator(locator, **kwargs):
        by, value = locator
        return by, value.format(**kwargs)

    # --- Явные ожидания ---

    def wait_until(self, condition, timeout=DEFAULT_WAIT_TIME):
        """Ждёт выполнения произвольного условия (expected_condition или callable)."""
        return WebDriverWait(self.driver, timeout).until(condition)

    def find_visible_element(self, locator, timeout=DEFAULT_WAIT_TIME):
        return self.wait_until(
            expected_conditions.visibility_of_element_located(locator),
            timeout,
        )

    def find_clickable_element(self, locator, timeout=DEFAULT_WAIT_TIME):
        return self.wait_until(
            expected_conditions.element_to_be_clickable(locator),
            timeout,
        )

    def wait_until_text_in_element(self, locator, text, timeout=DEFAULT_WAIT_TIME):
        """Ждёт, пока внутри элемента появится указанный текст."""
        self.wait_until(
            expected_conditions.text_to_be_present_in_element(locator, text),
            timeout,
        )

    # --- Браузер: адресная строка, окна, JavaScript ---

    def get_current_url(self):
        """Возвращает URL активного окна."""
        return self.driver.current_url

    def execute_script(self, script):
        """Выполняет JavaScript в браузере (когда штатного API Selenium недостаточно)."""
        return self.driver.execute_script(script)

    def switch_to_window(self, index):
        """Переключает драйвер на окно браузера с указанным индексом (0 — исходное)."""
        self.driver.switch_to.window(self.driver.window_handles[index])

    def wait_until_url_is(self, url, timeout=DEFAULT_WAIT_TIME):
        """Ждёт, пока текущий URL страницы не совпадёт с переданным."""
        self.wait_until(expected_conditions.url_to_be(url), timeout)

    def wait_until_number_of_windows_is(self, number, timeout=DEFAULT_WAIT_TIME):
        """Ждёт, пока в браузере не откроется указанное количество окон."""
        self.wait_until(
            expected_conditions.number_of_windows_to_be(number), timeout
        )

    # --- Действия с элементами ---

    def click_element(self, locator, timeout=DEFAULT_WAIT_TIME):
        self.find_clickable_element(locator, timeout).click()

    def send_text_to_element(self, locator, text, timeout=DEFAULT_WAIT_TIME):
        element = self.find_clickable_element(locator, timeout)
        element.send_keys(text)

    def get_element_text(self, locator, timeout=DEFAULT_WAIT_TIME):
        return self.find_visible_element(locator, timeout).text

    # --- Служебное ---

    def close_cookie_banner(self):
        """Закрывает куки-баннер, если показан (иначе он перекрывает элементы внизу страницы)."""
        try:
            self.click_element(BasePageLocators.COOKIE_BANNER_BUTTON, timeout=3)
        except TimeoutException:
            pass
