from playwright.sync_api import Page

from framework.ui.constants.elements import LocatorTemplates
from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class DynamicControlPage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_text("Dynamic Controls", exact=True), "Dynamic Controls Page Header")
        super().__init__(page, unique_element, "Dynamic Controls page")

        self._enable_btn = Button(page, page.get_by_role("button", name="Enable"), "Enable button")
        self._input_field = Input(page, page.get_by_role("textbox"), "Input field")

    def click_enable_button(self) -> None:
        self._enable_btn.click()

    def is_input_field_enabled(self) -> bool:
        return self._input_field.state.is_enabled()

    def input_text_into_input_field(self, text: str) -> None:
        self._input_field.type_text(text)

    def get_value_from_input_field(self) -> str:
        return self._input_field.get_value()

    def wait_for_input_field_enabled(self) -> None:
        self._input_field.state.wait_for_enabled()