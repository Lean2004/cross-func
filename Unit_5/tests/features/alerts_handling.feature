Feature: Javascript Alerts
As a user, I want to handle Javascript Alerts

@alerts @fixture.register_dialog_handler
Scenario: Accept a Javascript alert
    Given the main page is open
    When I navigate to the "JavaScript Alerts" page
    And I trigger the JS alert
    Then the alert success message is displayed