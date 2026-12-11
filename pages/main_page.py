from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from utils.config import DEFAULT_WAIT_TIME
from utils.data import ORDER_BUTTON_BOTTOM, ORDER_BUTTON_TOP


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
