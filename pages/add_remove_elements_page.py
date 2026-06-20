from playwright.sync_api import expect

from pages.base_page import BasePage


class AddRemoveElementsPage(BasePage):
    def open(self, url: str) -> None:
        self.goto(url)

    def add_elements(self, count: int) -> None:
        add_button = self.page.get_by_role("button", name="Add Element")
        for _ in range(count):
            add_button.click()

    def delete_first(self) -> None:
        self.page.get_by_role("button", name="Delete").first.click()

    def delete_all(self) -> None:
        delete_buttons = self.page.get_by_role("button", name="Delete")
        while delete_buttons.count() > 0:
            delete_buttons.first.click()

    def expect_delete_count(self, count: int) -> None:
        expect(self.page.get_by_role("button", name="Delete")).to_have_count(count)
