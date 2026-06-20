from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    def open(self, url: str) -> None:
        self.goto(url)

    def login(self, username: str, password: str) -> None:
        self.page.get_by_label("Username").fill(username)
        self.page.get_by_label("Password").fill(password)
        self.page.get_by_role("button", name="Login").click()

    def logout(self) -> None:
        self.page.get_by_role("link", name="Logout").click()

    def expect_success(self) -> None:
        flash_message = self.page.locator("#flash")
        expect(flash_message).to_be_visible()
        expect(flash_message).to_contain_text("You logged into a secure area!")

    def expect_error(self, message: str) -> None:
        flash_message = self.page.locator("#flash")
        expect(flash_message).to_be_visible()
        expect(flash_message).to_contain_text(message)

    def expect_login_form_visible(self) -> None:
        expect(self.page.get_by_label("Username")).to_be_visible()
        expect(self.page.get_by_role("button", name="Login")).to_be_visible()
