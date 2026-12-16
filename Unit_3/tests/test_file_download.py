from pathlib import Path

import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from framework.utils import file_utils
from pages.file_download_page import FileDownloadPage
from pages.main_page import MainPage


@pytest.mark.file_download
@pytest.mark.usefixtures("cleanup_download_dir")
class TestFileDownload:

    def test_check_that_file_downloaded(self, browser: Browser, test_file_name: str, download_dir: Path):
        # Implement test case:
        browser.open_url(TEST_APP_URL)

        main_page = MainPage(browser.page)
        main_page.click_navigation_link("File Download")

        download_page = FileDownloadPage(browser.page)
        download_page.wait_for_page_to_load()
        assert download_page.is_file_enabled(test_file_name) is True

        downloaded_file_path = download_page.download_file(test_file_name, download_dir)
        assert file_utils.is_file_exist(downloaded_file_path) is True        