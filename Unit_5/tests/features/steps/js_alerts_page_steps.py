from behave import when, then
from pages.js_alerts_page import JavaScriptAlertsPage

@when('I trigger the JS alert')
def step_impl(context):
    js_alerts_page: JavaScriptAlertsPage = context.page_factory.get_page(JavaScriptAlertsPage)
    js_alerts_page.wait_for_page_to_load()
    
    js_alerts_page.trigger_js_alert()

@then('the alert success message is displayed')
def step_impl(context):
    js_alerts_page: JavaScriptAlertsPage = context.page_factory.get_page(JavaScriptAlertsPage)

    message = js_alerts_page.get_result_message()
    assert message == context.test_config.get("alert_success_message")