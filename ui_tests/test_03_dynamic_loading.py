from playwright.sync_api import Page, expect

def test_dynamic_loading_shows_hello_world(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")

    start_button = page.get_by_role("button", name="Start")
    
    start_button.click()

    flash_message = page.locator("#finish")
    flash_message.wait_for(state="visible")
    expect(flash_message).to_be_visible()
    expect(flash_message).to_contain_text("Hello World!")
