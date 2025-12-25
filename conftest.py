import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from data.urls import Urls
from web_pages.ui_worker_web import UIWorkerWeb


@pytest.fixture(params=['chrome', 'firefox'])
def driver_do(request):
    if request.param == 'chrome':
        options = webdriver.ChromeOptions()
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    elif request.param == 'firefox':
        options = webdriver.FirefoxOptions()
        service = FirefoxService(GeckoDriverManager(version="v0.34.0").install())
        driver = webdriver.Firefox(service=service, options=options)

    driver.set_window_size(1920, 1080)
    driver.get(Urls.url_main)

    yield driver
    driver.quit()


@pytest.fixture
def pages(driver_do):
    return UIWorkerWeb(driver_do)


@pytest.fixture
def login(pages):
    pages.login()