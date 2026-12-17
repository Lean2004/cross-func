Feature: Element State
As a user, I want to check the state of an element

@elementstate
Scenario: Check element state
    Given the main page is open
    When I navigate to the "Dynamic Controls" page
    Then I click the enable button
    And write in the field