from pathlib import Path

from pages.upload_page import UploadPage

EXAMPLE_FILE = Path(__file__).resolve().parent.parent / "test_data" / "example.txt"


def test_file_upload_shows_filename(page, settings):
    upload_page = UploadPage(page)
    upload_page.open(settings["upload_url"])
    upload_page.upload_file(str(EXAMPLE_FILE))
    upload_page.submit()
    upload_page.expect_uploaded_filename("example.txt")
