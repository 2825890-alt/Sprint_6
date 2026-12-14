from selenium.webdriver.common.by import By


class BasePageLocators:
    # Кнопка принятия куки-баннера («да все привыкли»)
    COOKIE_BANNER_BUTTON = (By.XPATH, '//button[contains(@class, "App_CookieButton")]')

    # Логотип «Самоката» в шапке (ведёт на главную страницу «Самоката»)
    SCOOTER_LOGO = (By.XPATH, '//a[contains(@class, "Header_LogoScooter")]')

    # Логотип Яндекса в шапке (открывается в новом окне, ведёт на ya.ru с редиректом)
    YANDEX_LOGO = (By.XPATH, '//a[contains(@class, "Header_LogoYandex")]')

    # Кнопка «Заказать» в шапке — верхняя точка входа в сценарий заказа
    ORDER_BUTTON_HEADER = (
        By.XPATH,
        '//div[contains(@class, "Header_Nav")]//button[text()="Заказать"]',
    )
