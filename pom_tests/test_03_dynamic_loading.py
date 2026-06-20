from pages.dynamic_loading_page import DynamicLoadingPage


def test_dynamic_loading_shows_hello_world(page, settings):
    dynamic_loading_page = DynamicLoadingPage(page)
    dynamic_loading_page.open(settings["dynamic_loading_1_url"])
    dynamic_loading_page.click_start()
    dynamic_loading_page.wait_for_hello_world()
    dynamic_loading_page.expect_hello_world_visible()
