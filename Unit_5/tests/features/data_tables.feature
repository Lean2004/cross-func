Feature: Sortable Data Tables
As a user I want to verify data tables calculations

@datatable
Scenario: Sum of the Due column in Example 1
    Given the main page is open
    When I navigate to the "Sortable Data Table" page
    Then the sum of the Due column in Example 1 equals 251.0