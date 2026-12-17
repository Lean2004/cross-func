import pytest
import allure

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage


@allure.epic("Cookies Policy")
@allure.feature("Cookies Banner")
@pytest.mark.unit_4
class TestCookiesPolicy:
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Verify that the cookies banner can be dismissed")
    def test_dismiss_cookies_banner(self, browser: Browser) -> None:
        with allure.step("Open the application and verify that the cookies form is displayed"):
            browser.open_url(TEST_APP_URL)

            cookies_form = MainPage(browser.page).cookies_form
            cookies_form.wait_for_page_to_load()
            assert cookies_form.is_page_open()


        with allure.step("Click the Accept Cookies button and verify that the cookies form is closed"):
            cookies_form.click_accept_cookies_button()
            assert not cookies_form.is_page_open()
