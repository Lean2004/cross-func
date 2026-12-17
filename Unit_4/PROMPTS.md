Asked
Look into the three test files with four test cases within in the "tests" folder.

Using everything within the folder "Unit_4", I need you to help me write a pytest hook on conftest.py that automatically runs the tests, takes a screenshot when a test fails, saves the page source at the point of failure, and attaches them both to the allure report.



Answered
The three files contain four pytest test methods: two credential tests, one cookies test, and one timer test. The credential domain test loops through domains internally, but still counts as one pytest case.

Your existing pytest.ini already configures Allure output in allure-results. Add this hook to conftest.py, along with import allure:

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Capture failures while the browser fixture is available.
    if report.when not in ("setup", "call") or not report.failed:
        return

    browser = item.funcargs.get("browser")
    if browser is None:
        return

    page = browser.page
    if page.is_closed():
        return

    allure.attach(
        page.screenshot(),
        name=f"{item.name} - failure screenshot",
        attachment_type=allure.attachment_type.PNG,
    )
    allure.attach(
        page.content(),
        name=f"{item.name} - failure page source",
        attachment_type=allure.attachment_type.HTML,
    )

The browser fixture is available during the test-call report, so the hook captures the page before fixture teardown closes it. If setup fails before the browser fixture is created, there is no page to capture.

Run the suite with pytest -m unit_4; the attachments will be included in the configured Allure results. I’m operating read-only, so I haven’t applied or run this change.



Changes
I read through it and it looked correct. Deleted a couple of comments and ran it a couple of times to make sure it worked correctly.