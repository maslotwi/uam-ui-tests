import pytest
from playwright.sync_api import Page, expect

def test_login_success(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    username_field = page.get_by_label("Username")
    password_field = page.get_by_label("Password")
    login_button = page.get_by_role("button", name="Login")
    

    username_field.fill("tomsmith")
    password_field.fill("SuperSecretPassword!")
    login_button.click()

    flash_message = page.locator("#flash")
    expect(flash_message).to_be_visible()
    expect(flash_message).to_contain_text("You logged into a secure area!")

def test_login_fail1(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    username_field = page.get_by_label("Username")
    password_field = page.get_by_label("Password")
    login_button = page.get_by_role("button", name="Login")
    

    username_field.fill("tomsmith")
    password_field.fill("NotSuperSecretPassword!")
    login_button.click()

    flash_message = page.locator("#flash")
    expect(flash_message).to_be_visible()
    expect(flash_message).to_contain_text("Your password is invalid! ")

def test_login_fail2(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    username_field = page.get_by_label("Username")
    password_field = page.get_by_label("Password")
    login_button = page.get_by_role("button", name="Login")
    

    username_field.fill("invalidUser")
    password_field.fill("SuperSecretPassword!")
    login_button.click()

    flash_message = page.locator("#flash")
    expect(flash_message).to_be_visible()
    expect(flash_message).to_contain_text("Your username is invalid!")


def test_logout_returns_to_login(page: Page, settings):
    page.goto(settings["login_url"])

    page.get_by_label("Username").fill(settings["valid_user"])
    page.get_by_label("Password").fill(settings["valid_pass"])
    page.get_by_role("button", name="Login").click()

    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")

    page.get_by_role("link", name="Logout").click()

    expect(page.get_by_label("Username")).to_be_visible()
    expect(page.get_by_role("button", name="Login")).to_be_visible()
