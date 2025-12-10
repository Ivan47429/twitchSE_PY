"""
Pytest configuration and fixtures
"""
import logging
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from utils.driver_factory import DriverFactory
from utils.screenshot_helper import ScreenshotHelper
from config.settings import SCREENSHOT_ON_FAILURE

logger = logging.getLogger(__name__)


@pytest.fixture(scope="function")
def driver() -> WebDriver:
    """
    Pytest fixture to create and manage WebDriver instance

    Yields:
        WebDriver: Configured Chrome WebDriver with mobile emulation

    Usage:
        def test_example(driver):
            driver.get("https://example.com")
    """
    logger.info("Setting up WebDriver")

    # Create driver
    driver_instance = DriverFactory.create_chrome_driver()

    yield driver_instance

    # Teardown
    logger.info("Tearing down WebDriver")
    DriverFactory.quit_driver(driver_instance)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook to capture test results and take screenshot on failure

    This hook runs after each test phase (setup, call, teardown) and
    automatically captures a screenshot if the test fails.
    """
    # Execute all other hooks to obtain the report object
    outcome = yield
    report = outcome.get_result()

    # Check if test failed and screenshot on failure is enabled
    if report.when == "call" and report.failed and SCREENSHOT_ON_FAILURE:
        # Get the driver fixture from the test
        driver = item.funcargs.get('driver')

        if driver:
            try:
                test_name = item.name
                logger.warning(f"Test '{test_name}' failed - capturing screenshot")
                ScreenshotHelper.capture_failure_screenshot(driver, test_name)
            except Exception as e:
                logger.error(f"Failed to capture failure screenshot: {e}")


@pytest.fixture(scope="session", autouse=True)
def setup_test_session():
    """
    Session-level fixture that runs once before all tests

    Performs any necessary setup before test execution begins
    """
    logger.info("Test session started")

    yield

    logger.info("Test session completed")


@pytest.fixture(scope="function", autouse=True)
def log_test_info(request):
    """
    Automatically log test information before and after each test

    Args:
        request: Pytest request object containing test information
    """
    test_name = request.node.name
    logger.info(f"Starting test: {test_name}")

    yield

    logger.info(f"Finished test: {test_name}")
