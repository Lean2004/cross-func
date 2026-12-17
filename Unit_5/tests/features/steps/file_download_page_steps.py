from behave import then
from pages.file_download_page import FileDownloadPage

@then('I click the file "{link_name}" and download it')
def step_impl(context, link_name):
    file_download_page: FileDownloadPage = context.page_factory.get_page(FileDownloadPage)
    file_download_page.wait_for_page_to_load()

    
    downloaded_file = file_download_page.download_file(link_name, context.download_dir)
    
    assert downloaded_file.is_file()
    