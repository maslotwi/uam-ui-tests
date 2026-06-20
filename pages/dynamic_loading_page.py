from playwright.sync_api import expect

from pages.base_page import BasePage


class DynamicLoadingPage(BasePage):
    def open(self, url: str) -> None:
        self.goto(url)

    def click_start(self) -> None:
        self.page.get_by_role("button", name="Start").click()

    def wait_for_hello_world(self) -> None:
        self.page.locator("#finish").wait_for(state="visible")

    def expect_hello_world_visible(self) -> None:
        finish = self.page.locator("#finish")
        expect(finish).to_be_visible()
        expect(finish).to_contain_text("Hello World!")
