import os
import sys

import pytest
from selenium import webdriver

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


@pytest.fixture
def driver():
    """Chrome via Selenium Manager. Headless by default; set HEADED=1 to watch it run."""
    options = webdriver.ChromeOptions()
    if not os.getenv("HEADED"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,1000")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
