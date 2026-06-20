from playwright.sync_api import expect

from pages.base_page import BasePage


class UploadPage(BasePage):
    def open(self, url: str) -> None:
        self.goto(url)

    def upload_file(self, file_path: str) -> None:
        self.page.locator("#file-upload").set_input_files(files=[file_path])

    def submit(self) -> None:
        self.page.locator("#file-submit").click()

    def expect_uploaded_filename(self, filename: str) -> None:
        uploaded_files = self.page.locator("#uploaded-files")
        uploaded_files.wait_for(state="visible")
        expect(uploaded_files).to_be_visible()
        expect(uploaded_files).to_contain_text(filename)
