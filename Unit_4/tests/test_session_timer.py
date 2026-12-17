import pytest
import allure

from playwright.sync_api import expect
from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage

EXPECTED_TIMER_VALUE = "00:00:00"

@allure.epic("Session Timer")
@allure.feature("Timer Functionality")
@pytest.mark.unit_4
class TestSessionTimer:
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Verify that the session timer displays the correct initial value")
    def test_check_timer_initial_value(self, browser: Browser) -> None:
        with allure.step("Open the application"):
            browser.open_url(TEST_APP_URL)

            main_page = MainPage(browser.page)

        with allure.step("Verify that the session timer displays the expected timer value"):
            expect(main_page._timer_label.locator).to_have_text(EXPECTED_TIMER_VALUE)