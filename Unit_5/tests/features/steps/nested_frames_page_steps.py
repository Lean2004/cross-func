from behave import then
from pages.frame_pages.nested_frames_page import NestedFramesPage

LEFT_FRAME_TEXT = "LEFT"
RIGHT_FRAME_TEXT = "RIGHT"

@then("I switch to the top-left frame")
def step_impl(context):
    nested_frames_page: NestedFramesPage = context.page_factory.get_page(NestedFramesPage)

    
    left_frame_text = nested_frames_page.get_left_frame_text()
    assert left_frame_text == LEFT_FRAME_TEXT

@then("I switch to the top-right frame")
def step_impl(context):
    nested_frames_page: NestedFramesPage = context.page_factory.get_page(NestedFramesPage)

    right_frame_text = nested_frames_page.get_right_frame_text()
    assert right_frame_text == RIGHT_FRAME_TEXT