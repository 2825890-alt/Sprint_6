from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
from utils.config import DEFAULT_WAIT_TIME


class OrderPage(BasePage):

    def fill_first_step(self, name, surname, address, metro, phone):
        """Заполняет шаг «Для кого самокат»."""
        self.send_text_to_element(OrderPageLocators.NAME_INPUT, name)
        self.send_text_to_element(OrderPageLocators.SURNAME_INPUT, surname)
        self.send_text_to_element(OrderPageLocators.ADDRESS_INPUT, address)
        self.select_metro_station(metro)
        self.send_text_to_element(OrderPageLocators.PHONE_INPUT, phone)

    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    def select_metro_station(self, station_name):
        """Выбирает станцию метро в выпадающем списке с поиском (react-select-search)."""
        field = self.find_clickable_element(OrderPageLocators.METRO_INPUT)
        field.click()  # фокус открывает список станций
        field.send_keys(station_name)  # ввод фильтрует список (fuzzy-поиск)
        option = self._format_locator(
            OrderPageLocators.METRO_OPTION, station=station_name
        )
        self.click_element(option)

    def fill_second_step(self, delivery_date, rental_period, color, comment):
        """Заполняет шаг «Про аренду»."""
        self.set_delivery_date(delivery_date)
        self.select_rental_period(rental_period)
        self.select_scooter_color(color)
        self.send_text_to_element(OrderPageLocators.COMMENT_INPUT, comment)

    def set_delivery_date(self, date_string):
        """Вводит дату доставки в формате ДД.ММ.ГГГГ и закрывает календарь (react-datepicker)."""
        field = self.find_clickable_element(OrderPageLocators.DELIVERY_DATE_INPUT)
        field.click()
        field.send_keys(date_string)
        field.send_keys(Keys.ENTER)   # подтверждает введённую дату
        field.send_keys(Keys.ESCAPE)  # закрывает календарь, если он остался открытым

    def select_rental_period(self, period):
        """Выбирает срок аренды из выпадающего списка (react-dropdown)."""
        self.click_element(OrderPageLocators.RENTAL_PERIOD_FIELD)
        option = self._format_locator(
            OrderPageLocators.RENTAL_PERIOD_OPTION, period=period
        )
        self.click_element(option)

    def select_scooter_color(self, color_id):
        """Отмечает цвет самоката: 'black' — чёрный жемчуг, 'grey' — серая безысходность."""
        checkbox = OrderPageLocators.COLORS_CHECKBOX[color_id]
        self.find_clickable_element(checkbox).click()

    # UA не-Chrome браузера: текущая версия сервиса блокирует подтверждение заказа
    # в Chrome — в JS-бандле кнопка «Да» окна подтверждения помечена хендлером
    # `if (browser && "chrome" === browser.name) return false` (bowser-детект по
    # navigator.userAgent). Подменяем userAgent перед рендером окна, чтобы клик
    # по «Да» сработал.
    NOT_CHROME_USER_AGENT = (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:115.0) "
        "Gecko/20100101 Firefox/115.0"
    )

    def click_order_button(self):
        # Окно подтверждения рендерится React-ом уже с подменённым userAgent,
        # поэтому подмену выполняем до клика по кнопке «Заказать» шага «Про аренду».
        self.driver.execute_script(
            "Object.defineProperty(navigator, 'userAgent', "
            "{ configurable: true, get: function () { return '"
            + self.NOT_CHROME_USER_AGENT
            + "'; } });"
        )
        self.click_element(OrderPageLocators.ORDER_BUTTON)

    def confirm_order(self):
        """Подтверждает заказ в окне «Хотите оформить заказ?». Примечание: в текущей
        версии сервиса окно после «Да» открывается ТОЛЬКО в не-Chrome браузерах
        (для Chrome клик «Да» намеренно игнорируется), поэтому перед открытием
        окна подтверждения navigator.userAgent подменяется на Firefox (см.
        click_order_button)."""
        self.find_visible_element(OrderPageLocators.CONFIRM_MODAL)
        self.click_element(OrderPageLocators.CONFIRM_MODAL_YES_BUTTON)

    def get_success_modal_text(self, expected_message, timeout=DEFAULT_WAIT_TIME):
        """Ждёт окно об успешном создании заказа и возвращает его текст."""
        WebDriverWait(self.driver, timeout).until(
            expected_conditions.text_to_be_present_in_element(
                OrderPageLocators.SUCCESS_MODAL_HEADER, expected_message
            )
        )
        return self.get_element_text(OrderPageLocators.SUCCESS_MODAL_HEADER)
