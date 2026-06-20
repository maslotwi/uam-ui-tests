from pathlib import Path

from playwright.sync_api import Page, expect

EXAMPLE_FILE = Path(__file__).resolve().parent.parent / "test_data" / "example.txt"


def test_file_upload_shows_filename(page: Page):
    page.goto("https://the-internet.herokuapp.com/upload")

    upload_input = page.locator("#file-upload")
    upload_input.set_input_files(files=[str(EXAMPLE_FILE)])
    start_button = page.locator("#file-submit")
    start_button.click()

    flash_message = page.locator("#uploaded-files")
    flash_message.wait_for(state="visible")
    expect(flash_message).to_be_visible()
    expect(flash_message).to_contain_text("example.txt")
