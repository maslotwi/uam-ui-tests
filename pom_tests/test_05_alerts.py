from pages.alerts_page import AlertsPage


def test_javascript_alerts(page, settings):
    alerts_page = AlertsPage(page)
    alerts_page.open(settings["alerts_url"])

    alerts_page.accept_alert()
    alerts_page.expect_result("You successfully clicked an alert")

    alerts_page.dismiss_confirm()
    alerts_page.expect_result("You clicked: Cancel")

    input_text = "Test Playwright"
    alerts_page.accept_prompt(input_text)
    alerts_page.expect_result(f"You entered: {input_text}")
