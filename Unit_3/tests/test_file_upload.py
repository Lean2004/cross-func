from pathlib import Path

import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.file_upload_page import FileUploadPage
from pages.main_page import MainPage


FILE_NAME = "test_file.txt"

@pytest.mark.file_upload
class TestFileUpload:

    def test_check_that_file_uploaded(self, browser: Browser, file_for_upload: Path):
        browser.open_url(TEST_APP_URL)

        main_page = MainPage(browser.page)
        main_page.click_navigation_link("File Upload")

        upload_page = FileUploadPage(browser.page)
        upload_page.wait_for_page_to_load()
        assert upload_page.is_page_open() is True

        upload_page.upload_file(file_for_upload)
        assert upload_page.get_uploaded_file_name() == FILE_NAME