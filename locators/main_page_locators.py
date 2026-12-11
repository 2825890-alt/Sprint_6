from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка «Заказать» внизу страницы (раздел «Как это работает») — нижняя точка входа
    ORDER_BUTTON_FINISH = (
        By.XPATH,
        '//div[contains(@class, "Home_FinishButton")]//button[text()="Заказать"]',
    )

    # Стрелочка вопроса аккордеона «Вопросы о важном»; {index} — номер вопроса, 0..7
    FAQ_QUESTION_BUTTON = (By.XPATH, '//div[@id="accordion__heading-{index}"]')

    # Панель-ответ аккордеона «Вопросы о важном»; {index} — номер вопроса, 0..7
    FAQ_ANSWER_PANEL = (By.XPATH, '//div[@id="accordion__panel-{index}"]')
