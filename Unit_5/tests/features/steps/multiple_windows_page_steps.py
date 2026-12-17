from behave import then
from pages.multiple_windows_pages.new_window_page import NewWindowPage
from pages.multiple_windows_pages.open_new_window_page import OpenNewWindowPage

NEW_WINDOW_TEXT = "New Window"

@then("I click the 'Click Here' button and open a new window")
def step_impl(context):
    open_new_window_page: OpenNewWindowPage = context.page_factory.get_page(OpenNewWindowPage)
    
    new_page = context.browser.open_in_new_tab(
    open_new_window_page.click_click_here_link
)
    new_window_page = NewWindowPage(new_page)

    new_window_page = NewWindowPage(context.browser.page)
    new_window_page.wait_for_page_to_load()

    assert new_window_page.get_new_window_label_text() == NEW_WINDOW_TEXT