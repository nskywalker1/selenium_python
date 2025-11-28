import pytest
from selenium import webdriver
import sys, os

# Добавляємо корінь проєкту в sys.path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
