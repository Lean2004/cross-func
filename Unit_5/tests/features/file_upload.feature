Feature: File Upload
As a user, I want to upload a file

@upload
Scenario: Upload a file
    Given the main page is open
    When I navigate to the "File Upload" page
    Then I select and upload the "test_file.txt" file