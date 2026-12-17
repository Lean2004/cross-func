import math
from pages.data_tables_page import DataTablesPage 

from behave import then
from pages.js_alerts_page import JavaScriptAlertsPage

TOLERANCE = 0.01

@then('the sum of the Due column in Example 1 equals {expected_sum:f}')
def step_impl(context, expected_sum):
    data_tables_page:DataTablesPage = context.page_factory.get_page(DataTablesPage)
    data_tables_page.wait_for_page_to_load()
    assert data_tables_page.is_page_open() is True

    content = data_tables_page.get_table1_content()
    actual_sum = sum(float(row["Due"].replace("$","").strip()) for row in content)
    assert math.isclose(actual_sum, expected_sum, abs_tol=TOLERANCE)