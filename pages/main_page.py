from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from utils.config import BASE_URL, DEFAULT_WAIT_TIME, REDIRECT_WAIT_TIME
from utils.data import ORDER_BUTTON_BOTTOM, ORDER_BUTTON_TOP, YANDEX_LANDING_URL_KEYWORDS


class MainPage(BasePage):
    # Точки входа в сценарий заказа
    ORDER_BUTTONS = {
        ORDER_BUTTON_TOP: BasePageLocators.ORDER_BUTTON_HEADER,
        ORDER_BUTTON_BOTTOM: MainPageLocators.ORDER_BUTTON_FINISH,
    }

    def click_order_button(self, entry_point):
        """Клик по кнопке «Заказать»: entry_point — 'top' (шапка) или 'bottom' (низ страницы)."""
        self.click_element(self.ORDER_BUTTONS[entry_point])

    def click_faq_question(self, question_index):
        """Раскрывает пункт аккордеона «Вопросы о важном» (индекс 0..7)."""
        locator = self._format_locator(
            MainPageLocators.FAQ_QUESTION_BUTTON, index=question_index
        )
        self.click_element(locator)

    def get_faq_answer_text(self, question_index, timeout=DEFAULT_WAIT_TIME):
        """Возвращает текст раскрывшегося ответа (панель аккордеона)."""
        locator = self._format_locator(
            MainPageLocators.FAQ_ANSWER_PANEL, index=question_index
        )
        return self.find_visible_element(locator, timeout).text

    def click_scooter_logo(self):
        self.click_element(BasePageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        self.click_element(BasePageLocators.YANDEX_LOGO)

    # --- Переходы по логотипам в шапке ---

    def wait_main_page_opened(self, timeout=DEFAULT_WAIT_TIME):
        """Ждёт перехода на главную страницу «Самоката» и возвращает её URL."""
        self.wait_until_url_is(BASE_URL, timeout)
        return self.get_current_url()

    def wait_new_window_and_switch_to_it(self, timeout=DEFAULT_WAIT_TIME):
        """Ждёт открытия нового окна браузера и переключает драйвер на него."""
        self.wait_until_number_of_windows_is(2, timeout)
        self.switch_to_window(1)

    def wait_yandex_redirect_completed(self, timeout=REDIRECT_WAIT_TIME):
        """Ждёт, пока в активном окне завершится редирект по логотипу Яндекса,
        и возвращает итоговый URL.

        Логотип ведёт на ya.ru; в настоящее время ya.ru сам является главной
        страницей Яндекса, ранее редиректом открывалась главная страница Дзена.
        Сервис ya.ru периодически меняет цель редиректа (Дзен / Поиск Яндекса /
        ya.ru), поэтому принимаются все актуальные варианты — см.
        YANDEX_LANDING_URL_KEYWORDS в utils/data.py."""
        self.wait_until(
            lambda _: any(
                keyword in self.get_current_url()
                for keyword in YANDEX_LANDING_URL_KEYWORDS
            ),
            timeout,
        )
        return self.get_current_url()
