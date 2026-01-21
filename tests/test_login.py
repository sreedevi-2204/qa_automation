from pages.login_page import LoginPage

def test_valid_login(driver):
    login = LoginPage(driver)
    login.login("tomsmith", "SuperSecretPassword!")
    assert "secure" in driver.current_url


def test_invalid_login(driver):
    login = LoginPage(driver)
    login.login("wronguser", "wrongpass")
    msg = login.get_message()
    assert "invalid" in msg.lower()
