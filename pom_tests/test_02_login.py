from pages.login_page import LoginPage


def test_login_success(page, settings):
    login_page = LoginPage(page)
    login_page.open(settings["login_url"])
    login_page.login(settings["valid_user"], settings["valid_pass"])
    login_page.expect_success()


def test_login_fail_invalid_password(page, settings):
    login_page = LoginPage(page)
    login_page.open(settings["login_url"])
    login_page.login(settings["valid_user"], "NotSuperSecretPassword!")
    login_page.expect_error("Your password is invalid! ")


def test_login_fail_invalid_username(page, settings):
    login_page = LoginPage(page)
    login_page.open(settings["login_url"])
    login_page.login("invalidUser", settings["valid_pass"])
    login_page.expect_error("Your username is invalid!")


def test_logout_returns_to_login(page, settings):
    login_page = LoginPage(page)
    login_page.open(settings["login_url"])
    login_page.login(settings["valid_user"], settings["valid_pass"])
    login_page.expect_success()
    login_page.logout()
    login_page.expect_login_form_visible()
