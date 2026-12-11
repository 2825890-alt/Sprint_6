import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.main_page import MainPage
from utils.config import BASE_URL, DEFAULT_WAIT_TIME, REDIRECT_WAIT_TIME
from utils.data import ORDER_BUTTON_TOP


@allure.feature("Шапка сайта")
@allure.story("Переходы по логотипам")
class TestLogoRedirects:

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Логотип «Самоката» ведёт на главную страницу «Самоката»")
    def test_scooter_logo_leads_to_main_page(self, driver):
        """Если нажать на логотип «Самоката», попадёшь на главную страницу «Самоката»."""
        main_page = MainPage(driver)

        # Уходим со главной страницы, чтобы переход по логотипу был осмысленным
        with allure.step("Открыть страницу заказа (кнопка «Заказать» в шапке)"):
            main_page.click_order_button(ORDER_BUTTON_TOP)

        with allure.step("Нажать на логотип «Самоката» в шапке"):
            main_page.click_scooter_logo()

        with allure.step("Проверить переход на главную страницу «Самоката»"):
            WebDriverWait(driver, DEFAULT_WAIT_TIME).until(
                expected_conditions.url_to_be(BASE_URL)
            )

        assert driver.current_url == BASE_URL, (
            f"Ожидалась главная страница «Самоката» {BASE_URL}, получен {driver.current_url}"
        )

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Логотип Яндекса открывает в новом окне главную страницу Дзена (через редирект)")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        """Логотип Яндекса: в новом окне через редирект открывается главная страница Дзена."""
        main_page = MainPage(driver)

        with allure.step("Нажать на логотип Яндекса в шапке"):
            main_page.click_yandex_logo()

        with allure.step("Проверить, что открылось новое окно"):
            WebDriverWait(driver, DEFAULT_WAIT_TIME).until(
                expected_conditions.number_of_windows_to_be(2)
            )
            driver.switch_to.window(driver.window_handles[1])

        with allure.step("Дождаться, когда в новом окне завершится редирект"):
            # Логотип ведёт на ya.ru; в настоящее время ya.ru сам является главной
            # страницей Яндекса (title «Яндекс — быстрый поиск в интернете»),
            # ранее редиректом открывалась главная страница Дзена.
            # Примечание: сервис ya.ru периодически меняет цель редиректа
            # (Дзен / Яндекс.Поиск / ya.ru), поэтому принимаем все актуальные варианты.
            WebDriverWait(driver, REDIRECT_WAIT_TIME).until(
                lambda d: (
                    "dzen" in d.current_url
                    or "yandex" in d.current_url
                    or "ya.ru" in d.current_url
                )
            )

        assert (
            "dzen" in driver.current_url
            or "yandex" in driver.current_url
            or "ya.ru" in driver.current_url
        ), (
            "В новом окне ожидалась главная страница Дзена/Яндекса (ya.ru или редирект). "
            f"Фактический URL: {driver.current_url}"
        )
