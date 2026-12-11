from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Шаг 1 «Для кого самокат»
    NAME_INPUT = (By.XPATH, '//input[@placeholder="* Имя"]')
    SURNAME_INPUT = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    ADDRESS_INPUT = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    METRO_INPUT = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    METRO_OPTION = (
        By.XPATH,
        '//div[contains(@class, "select-search__select")]'
        '//button[contains(@class, "Order_SelectOption")]'
        '[.//div[contains(@class, "Order_Text") and text()="{station}"]]',
    )
    PHONE_INPUT = (By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]')
    NEXT_BUTTON = (
        By.XPATH,
        '//div[contains(@class, "Order_NextButton")]//button[text()="Далее"]',
    )

    # Шаг 2 «Про аренду»
    DELIVERY_DATE_INPUT = (By.XPATH, '//input[@placeholder="* Когда привезти самокат"]')
    RENTAL_PERIOD_FIELD = (By.XPATH, '//div[contains(@class, "Dropdown-control")]')
    RENTAL_PERIOD_OPTION = (
        By.XPATH,
        '//div[contains(@class, "Dropdown-option") and text()="{period}"]',
    )
    COLORS_CHECKBOX = {
        "black": (By.ID, "black"),  # чёрный жемчуг
        "grey": (By.ID, "grey"),    # серая безысходность
    }
    COMMENT_INPUT = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')
    ORDER_BUTTON = (
        By.XPATH,
        '//div[contains(@class, "Order_Buttons")]//button[text()="Заказать"]',
    )

    # Окно подтверждения «Хотите оформить заказ?»
    CONFIRM_MODAL = (By.XPATH, '//div[contains(@class, "Order_Modal")]')
    CONFIRM_MODAL_YES_BUTTON = (
        By.XPATH,
        '//div[contains(@class, "Order_Modal")]//button[text()="Да"]',
    )

    # Окно успешного создания заказа («Заказ оформлен»)
    SUCCESS_MODAL_HEADER = (
        By.XPATH,
        '//div[contains(@class, "Order_Modal")]//div[contains(@class, "Order_ModalHeader")]',
    )
