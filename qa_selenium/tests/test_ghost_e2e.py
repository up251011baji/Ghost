import pytest
from pages.home_page import HomePage
from pages.admin_page import AdminPage


def test_home_page_loads(driver):
    home = HomePage(driver)
    home.open_home()

    assert home.page_loaded()
    assert "localhost" in home.get_current_url()


def test_home_page_has_content(driver):
    home = HomePage(driver)
    home.open_home()

    text = home.get_body_text()

    assert len(text.strip()) > 0


def test_admin_page_loads(driver):
    admin = AdminPage(driver)
    admin.open_admin()

    assert admin.admin_loaded()
    assert "/ghost" in admin.get_current_url()


@pytest.mark.parametrize("invalid_path", [
    "/pagina-que-no-existe",
    "/ghost/ruta-invalida",
    "/1234567890"
])
def test_invalid_routes_show_content(driver, invalid_path):
    home = HomePage(driver)
    home.open_url(invalid_path)

    text = home.get_body_text()

    assert len(text.strip()) > 0


def test_long_url_does_not_crash_site(driver):
    home = HomePage(driver)
    long_path = "/" + ("a" * 100)

    home.open_url(long_path)

    assert home.page_loaded()
    assert len(home.get_body_text().strip()) > 0