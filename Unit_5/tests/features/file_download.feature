Feature: File Download
As a user, I want to download a file

@download @fixture.cleanup_download_dir
Scenario: Download a file
    Given the main page is open
    When I navigate to the "File Download" page
    Then I click the file "test_file.txt" and download it