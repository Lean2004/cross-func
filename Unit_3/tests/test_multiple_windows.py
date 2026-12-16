import pytest
from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.multiple_windows_pages.new_window_page import NewWindowPage
from pages.multiple_windows_pages.open_new_window_page import OpenNewWindowPage

NEW_WINDOW_TEXT = 'New Window'

class TestMultipleWindows:

    @pytest.mark.windows
    def test_interact_with_new_window(self, browser: Browser):
        browser.open_url(TEST_APP_URL)
        
        # Implement test case
        main_page = MainPage(browser.page)
        main_page.click_navigation_link("Multiple Windows")

        open_new_window_page = OpenNewWindowPage(browser.page)
        open_new_window_page.wait_for_page_to_load()
        assert open_new_window_page.is_page_open() is True

        open_new_window_page.click_click_here_link()
        browser.window.switch_to_last_window()

        new_window_page = NewWindowPage(browser.page)
        new_window_page.wait_for_page_to_load()
        assert new_window_page.get_new_window_label_text() == NEW_WINDOW_TEXT