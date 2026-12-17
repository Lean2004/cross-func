from behave import then
from pages.dynamic_controls_page import DynamicControlPage
from framework.utils import string_utils

@then('I click the enable button')
def step_impl(context):
    dynamic_controls_page: DynamicControlPage = context.page_factory.get_page(DynamicControlPage)
    
    dynamic_controls_page.click_enable_button()
    dynamic_controls_page.wait_for_input_field_enabled()
    assert dynamic_controls_page.is_input_field_enabled() is True

    
@then('write in the field')
def step_impl(context):
    dynamic_controls_page: DynamicControlPage = context.page_factory.get_page(DynamicControlPage)
        
    random_text = string_utils.generate_random_string()
    dynamic_controls_page.input_text_into_input_field(random_text)
        
    input_value = dynamic_controls_page.get_value_from_input_field()
    assert input_value == random_text
    