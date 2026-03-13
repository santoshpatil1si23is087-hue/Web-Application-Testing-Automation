import os
import pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="class")
def setup(request):
    """
    Setup fixture to initialize the Chrome WebDriver before tests
    and teardown after tests.
    """
    # Setup Chrome options
    options = Options()
    # options.add_argument('--headless') # Uncomment to run in headless mode
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--disable-gpu')
    
    # Initialize WebDriver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    # implicit wait
    driver.implicitly_wait(10)
    
    # pass driver to test class
    request.cls.driver = driver
    
    yield
    
    # Teardown
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
    """
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.when == "call" or report.when == "setup":
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            file_name = report.nodeid.replace("::", "_") + ".png"
            file_name = file_name.replace("/", "_").replace(".py", "")
            
            # create screenshots directory if not exist
            screenshots_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            
            filepath = os.path.join(screenshots_dir, file_name)
            
            # Get driver instance from fixture to capture screenshot
            driver = item.funcargs.get("setup", None)
            if not driver:
                # If setup fixture returns None, try to get it from class attributes
                if hasattr(item, "cls") and hasattr(item.cls, "driver"):
                    driver = item.cls.driver

            if driver:
                driver.save_screenshot(filepath)
                # attach screenshot to HTML report
                if file_name:
                    html = '<div><img src="../screenshots/%s" alt="screenshot" style="width:600px;height:350px;" ' \
                           'onclick="window.open(this.src)" align="right"/></div>' % file_name
                    extra.append(pytest_html.extras.html(html))
        report.extra = extra

def pytest_html_report_title(report):
    """Modify report title"""
    report.title = "Selenium Web App Automation Test Report"
