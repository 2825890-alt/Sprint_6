import allure

from pages.main_page import MainPage
from utils.config import BASE_URL
from utils.data import ORDER_BUTTON_TOP, YANDEX_LANDING_URL_KEYWORDS


@allure.feature("Шапка сайта")
@allure.story("Переходы по логотипами")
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
            main_page_url = main_page.wait_main_page_opened()

        assert main_page_url == BASE_URL, (
            f"Ожидалась главная страница «Самоката» {BASE_URL}, получен {main_page_url}"
        )

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Логотип Яндекса открывает в новом окне главную страницу Дзена (через редирект)")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        """Логотип Яндекса: в новом окне через редирект открывается главная страница Дзена."""
        main_page = MainPage(driver)

        with allure.step("Нажать на логотип Яндекса в шапке"):
            main_page.click_yandex_logo()

        with allure.step("Проверить, что открылось новое окно"):
            main_page.wait_new_window_and_switch_to_it()

        with allure.step("Дождаться, когда в новом окне завершится редирект"):
            new_window_url = main_page.wait_yandex_redirect_completed()

        assert any(
            keyword in new_window_url for keyword in YANDEX_LANDING_URL_KEYWORDS
        ), (
            "В новом окне ожидалась главная страница Дзена/Яндекса (ya.ru или редирект). "
            f"Фактический URL: {new_window_url}"
        )
