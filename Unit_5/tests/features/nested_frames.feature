Feature: Nested Frames
As a user I want to switch between different frames

@newwindow
Scenario: Open a new window
    Given the main page is open
    When I navigate to the "Frames" page
    And I navigate to the "Nested Frames" page
    Then I switch to the top-left frame
    And I switch to the top-right frame