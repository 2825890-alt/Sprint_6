import allure
import pytest

from pages.main_page import MainPage
from utils.data import FAQ_ABOUT_IMPORTANT


def normalize_space(text):
    """Убирает неразрывные пробелы и лишние пробелы/переносы для сравнения текстов."""
    return " ".join(text.replace("\xa0", " ").split())


@allure.feature("Главная страница")
@allure.story("Выпадающий список в разделе «Вопросы о важном»")
class TestQuestionsAboutImportantSection:
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("«{question}» — стрелочка раскрывает текст ответа")
    @pytest.mark.parametrize(
        "question, expected_answer, question_index",
        [(question, answer, index) for index, (question, answer) in enumerate(FAQ_ABOUT_IMPORTANT)],
        ids=[f"question_{number}" for number in range(1, len(FAQ_ABOUT_IMPORTANT) + 1)],
    )
    def test_question_button_opens_matching_answer(
        self, driver, question, expected_answer, question_index
    ):
        """Отдельный тест на каждый вопрос: при нажатии на стрелочку
        открывается текст соответствующего ответа."""
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

        with allure.step(f"Нажать стрелочку вопроса «{question}»"):
            main_page.click_faq_question(question_index)

        with allure.step("Проверить, что раскрылся соответствующий текст ответа"):
            actual_answer = normalize_space(
                main_page.get_faq_answer_text(question_index)
            )

        assert actual_answer == normalize_space(expected_answer), (
            f"Текст ответа на вопрос «{question}» не совпал с ожидаемым. "
            f"Ожидался: «{expected_answer}». Фактически: «{actual_answer}»"
        )
