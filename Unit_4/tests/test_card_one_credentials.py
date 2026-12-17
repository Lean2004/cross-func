from dataclasses import replace

import allure
import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from models.registration_creds import RegistrationCreds
from pages.main_page import MainPage
from pages.sign_up_form import SignUpForm

FIRST_CARD_INDICATOR = "1 / 4"
SECOND_CARD_INDICATOR = "2 / 4"


@allure.epic("User Registration")
@allure.feature("Credentials")

@pytest.mark.unit_4
class TestCardOneCredentials:
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Verify that the password policy is enforced correctly")
    def test_check_password_policy_compliance(
        self,
        browser: Browser,
        first_card_creds: RegistrationCreds,
    ) -> None:
        with allure.step("Open the application"):
            browser.open_url(TEST_APP_URL)
            
            main_page = MainPage(browser.page)
            sign_up_form = main_page.sign_up_form
            interests_form = main_page.interests_form


        with allure.step("Wait for page to load"):
            sign_up_form.wait_for_page_to_load()
            assert sign_up_form.get_page_indicator_text() == FIRST_CARD_INDICATOR


        with allure.step("Fill in the credentials and proceed to the next card"):
            self._fill_credentials(sign_up_form, first_card_creds)
            sign_up_form.click_next_button()

        with allure.step("Verify that the interests card is displayed"):
            assert interests_form.is_interests_title_displayed(), "Interests card should be displayed"
            assert interests_form.get_page_indicator_text() == SECOND_CARD_INDICATOR


    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Verify that the email domain extensions are acceptable")
    def test_check_email_domain_extensions(
        self,
        browser: Browser,
        second_card_creds: RegistrationCreds,
        domains: tuple[str, ...],
    ) -> None:
        for domain in domains:
            with allure.step(f"Open the application and verify the credentials card for domain '{domain}'"):
                browser.open_url(TEST_APP_URL)

                main_page = MainPage(browser.page)
                sign_up_form = main_page.sign_up_form
                interests_form = main_page.interests_form

                sign_up_form.wait_for_page_to_load()
                assert sign_up_form.get_page_indicator_text() == FIRST_CARD_INDICATOR


            with allure.step(f"Fill in the credentials with domain '{domain}' and proceed to the next card"):
                creds = replace(second_card_creds, domain_extension=domain)
                self._fill_credentials(sign_up_form, creds)
                sign_up_form.click_next_button()


            with allure.step(f"Verify that domain '{domain}' is accepted and the interests card is displayed"):
                assert interests_form.is_interests_title_displayed(), "Interests card should be displayed"
                assert interests_form.get_page_indicator_text() == SECOND_CARD_INDICATOR

    @staticmethod
    def _fill_credentials(sign_up_form: SignUpForm, creds: RegistrationCreds) -> None:
        sign_up_form.type_password(creds.password)
        sign_up_form.type_email(creds.email_name)
        sign_up_form.type_domain(creds.email_domain)
        sign_up_form.select_domain(creds.domain_extension)
        sign_up_form.accept_terms_conditions()
