from behave import then
from pages.file_upload_page import FileUploadPage

@then('I select and upload the "{file_name}" file')
def step_impl(context, file_name):
    file_upload_page: FileUploadPage = context.page_factory.get_page(FileUploadPage)
    file_upload_page.upload_file(file_name)
    assert file_upload_page.get_uploaded_file_name() == file_name
    