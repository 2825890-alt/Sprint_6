import allure
import pytest
from datetime import date, timedelta

from pages.main_page import MainPage
from pages.order_page import OrderPage
from utils.config import ORDER_URL
from utils.data import ORDER_FLOW_CASES, SUCCESS_ORDER_MESSAGE


def get_tomorrow_date_string():
    """Дата доставки — не раньше завтрашнего дня (правило сервиса)."""
    return (date.today() + timedelta(days=1)).strftime("%d.%m.%Y")


@allure.feature("Заказ самоката")
@allure.story("Позитивный сценарий заказа через обе точки входа с двумя наборами данных")
class TestOrderScooterFlow:

    @pytest.mark.parametrize(
        "entry_point, order_data",
        ORDER_FLOW_CASES,
        ids=["entry_top_button_data_set_1", "entry_bottom_button_data_set_2"],
    )
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Заказ самоката (точка входа: кнопка «{entry_point}»)")
    def test_full_positive_flow_creates_order(self, driver, entry_point, order_data):
        """Полный флоу: «Заказать» (одна из двух кнопок) → форма заказа →
        всплывающее окно об успешном создании заказа."""
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

        with allure.step("Нажать кнопку «Заказать» (точка входа в сценарий)"):
            main_page.click_order_button(entry_point)

        order_page = OrderPage(driver)
        with allure.step("Заполнить форму заказа — шаг «Для кого самокат»"):
            order_page.fill_first_step(
                name=order_data["name"],
                surname=order_data["surname"],
                address=order_data["address"],
                metro=order_data["metro"],
                phone=order_data["phone"],
            )
            order_page.click_next_button()

        with allure.step("Заполнить форму заказа — шаг «Про аренду»"):
            order_page.fill_second_step(
                delivery_date=get_tomorrow_date_string(),
                rental_period=order_data["rental_period"],
                color=order_data["color"],
                comment=order_data["comment"],
            )

        with allure.step("Нажать «Заказать» и подтвердить заказ в окне подтверждения"):
            order_page.click_order_button()
            order_page.confirm_order()

        with allure.step("Проверить появление окна об успешном создании заказа"):
            success_text = order_page.get_success_modal_text(SUCCESS_ORDER_MESSAGE)

        assert driver.current_url == ORDER_URL, (
            "Сценарий должен выполняться на странице заказа: "
            f"ожидался {ORDER_URL}, получен {driver.current_url}"
        )
        assert SUCCESS_ORDER_MESSAGE in success_text, (
            f"Ожидалось всплывающее окно с сообщением «{SUCCESS_ORDER_MESSAGE}». "
            f"Фактический текст окна: «{success_text}»"
        )
