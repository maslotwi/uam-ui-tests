from pages.add_remove_elements_page import AddRemoveElementsPage


def test_add_remove_elements(page, settings):
    add_remove_page = AddRemoveElementsPage(page)
    add_remove_page.open(settings["add_remove_url"])
    add_remove_page.add_elements(3)
    add_remove_page.expect_delete_count(3)
    add_remove_page.delete_first()
    add_remove_page.expect_delete_count(2)
    add_remove_page.delete_all()
    add_remove_page.expect_delete_count(0)
