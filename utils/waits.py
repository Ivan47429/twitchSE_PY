import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException
)

logger = logging.getLogger(__name__)


class CustomWaits:

    def __init__(self, driver: WebDriver, timeout: int = 10):
        self.driver = driver
        self.timeout = timeout

    def wait_for_element_present(self, locator: tuple, timeout: int = None) -> WebElement:
        wait_time = timeout or self.timeout
        try:
            logger.info(f"Waiting for element present: {locator}")
            element = WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_element_located(locator)
            )
            logger.info(f"Element found: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not present after {wait_time}s: {locator}")
            raise

    def wait_for_element_visible(self, locator: tuple, timeout: int = None) -> WebElement:
        wait_time = timeout or self.timeout
        try:
            logger.info(f"Waiting for element visible: {locator}")
            element = WebDriverWait(self.driver, wait_time).until(
                EC.visibility_of_element_located(locator)
            )
            logger.info(f"Element visible: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not visible after {wait_time}s: {locator}")
            raise

    def wait_for_element_clickable(self, locator: tuple, timeout: int = None) -> WebElement:
        wait_time = timeout or self.timeout
        try:
            logger.info(f"Waiting for element clickable: {locator}")
            element = WebDriverWait(self.driver, wait_time).until(
                EC.element_to_be_clickable(locator)
            )
            logger.info(f"Element clickable: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not clickable after {wait_time}s: {locator}")
            raise

    def wait_for_elements_present(self, locator: tuple, timeout: int = None) -> list:
        wait_time = timeout or self.timeout
        try:
            logger.info(f"Waiting for elements present: {locator}")
            elements = WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_all_elements_located(locator)
            )
            logger.info(f"Found {len(elements)} elements: {locator}")
            return elements
        except TimeoutException:
            logger.error(f"Elements not present after {wait_time}s: {locator}")
            raise

    def wait_for_page_load(self, timeout: int = None) -> bool:
        wait_time = timeout or self.timeout
        try:
            logger.info("Waiting for page to load")
            WebDriverWait(self.driver, wait_time).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            logger.info("Page loaded successfully")
            return True
        except TimeoutException:
            logger.error(f"Page did not load after {wait_time}s")
            raise

    def is_element_present(self, locator: tuple) -> bool:
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
