from playwright.sync_api import Page
from framework.ui.pages.base_page import BasePage
from framework.ui.elements.label import Label

class OpenNewWindowPage(BasePage):
    
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name="Opening a new window"), "Open New Window page heading")
        super().__init__(page, unique_element, "Open New Window Page")

    def click_click_here_link(self) -> None:
        click_here_link = Label(self.page, self.page.get_by_role("link", name="Click Here"), "Click Here link")
        click_here_link.click()
    