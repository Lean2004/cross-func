Feature: Multiple Windows
As a user I want to click on a link and open a new window

@newwindow
Scenario: Open a new window
    Given the main page is open
    When I navigate to the "Multiple Windows" page
    Then I click the 'Click Here' button and open a new window