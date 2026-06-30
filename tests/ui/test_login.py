import pytest

from pages.login_page import LoginPage
from data.users import USERS

@pytest.mark.parametrize("username, password", USERS)
def test_login(driver, username, password):
    login_page = LoginPage(driver)

    login_page.openWeb()
    login_page.login(username, password)


    if "inventory.html" in driver.current_url:
        assert True
    else:
        assert login_page.error_visible(), "El mensanje de error no se muestra."

