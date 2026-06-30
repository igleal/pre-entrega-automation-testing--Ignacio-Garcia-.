import pytest

from utils.helpers import get_chrome_driver

@pytest.fixture
def driver():
    driver = get_chrome_driver()
    yield driver
    driver.quit()

def pytest_html_report_title(report):
    report.title = "Pytest Selenium - UI/API"

@pytest.fixture
def user_data():
    return {
        "name": "Marco",
        "job": "Dev"
    }