import pytest
from playwright.sync_api import Page, expect

def test_javascript_alerts(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    result_message = page.locator("#result")

    page.once("dialog", lambda dialog: dialog.accept())
    page.get_by_role("button", name="Click for JS Alert").click()
    
    expect(result_message).to_have_text("You successfully clicked an alert")

    page.once("dialog", lambda dialog: dialog.dismiss())
    page.get_by_role("button", name="Click for JS Confirm").click()
    
    expect(result_message).to_have_text("You clicked: Cancel")

    input_text = "Test Playwright"
    
    page.once("dialog", lambda dialog: dialog.accept(input_text))
    page.get_by_role("button", name="Click for JS Prompt").click()
    
    expect(result_message).to_have_text(f"You entered: {input_text}")
