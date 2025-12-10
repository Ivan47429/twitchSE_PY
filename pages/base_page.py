import logging
import time
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from utils.waits import CustomWaits
from utils.screenshot_helper import ScreenshotHelper
from config.settings import (
    TIMEOUT_MEDIUM,
    SCROLL_PAUSE_TIME,
    SCROLL_AMOUNT,
    RETRY_DELAY
)

logger = logging.getLogger(__name__)


class BasePage:
    
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.waits = CustomWaits(driver, TIMEOUT_MEDIUM)
        self.screenshot_helper = ScreenshotHelper()

    def wait_for_element(self, locator: tuple, timeout: int = TIMEOUT_MEDIUM) -> WebElement:
        logger.info(f"Waiting for element: {locator}")
        return self.waits.wait_for_element_visible(locator, timeout)

    def wait_for_element_clickable(self, locator: tuple, timeout: int = TIMEOUT_MEDIUM) -> WebElement:
        logger.info(f"Waiting for element clickable: {locator}")
        return self.waits.wait_for_element_clickable(locator, timeout)

    def click_element(self, locator: tuple, timeout: int = TIMEOUT_MEDIUM, max_attempts: int = 3) -> None:
        logger.info(f"Clicking element: {locator}")
        element = self.wait_for_element_clickable(locator, timeout)

        for attempt in range(1, max_attempts + 1):
            try:
                element.click()
                logger.info("Element clicked successfully")
                return
            except ElementClickInterceptedException:
                if attempt < max_attempts:
                    logger.warning(f"Click intercepted on attempt {attempt}. Retrying...")
                    time.sleep(RETRY_DELAY)
                else:
                    logger.error("Click failed after all attempts")
                    raise

    def input_text(self, locator: tuple, text: str, timeout: int = TIMEOUT_MEDIUM) -> WebElement:
        logger.info(f"Entering text '{text}' into element: {locator}")
        element = self.wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(text)
        return element

    def input_text_and_submit(self, locator: tuple, text: str,
                              timeout: int = TIMEOUT_MEDIUM,
                              submit_key = Keys.RETURN) -> None:
        logger.info(f"Entering text '{text}' and submitting")
        element = self.input_text(locator, text, timeout)
        element.send_keys(submit_key)
        logger.info("Text entered and submitted")

    def is_element_present(self, locator: tuple) -> bool:
        return self.waits.is_element_present(locator)

    def verify_element(self, element_name: str, locator: tuple, condition: str,
                      timeout: int = TIMEOUT_MEDIUM) -> None:
        try:
            logger.info(f"Verifying {element_name} is {condition}")

            if condition == "visible":
                self.wait_for_element(locator, timeout)
                logger.info(f"✓ {element_name} is visible")

            elif condition == "clickable":
                self.wait_for_element_clickable(locator, timeout)
                logger.info(f"✓ {element_name} is clickable")

            elif condition == "present":
                if not self.is_element_present(locator):
                    raise TimeoutException(f"{element_name} is not present")
                logger.info(f"✓ {element_name} is present")

            else:
                raise ValueError(f"Unknown condition '{condition}' for {element_name}")

        except TimeoutException as e:
            error_msg = f"Verification failed: {element_name} is not {condition}. Locator: {locator}"
            logger.error(error_msg)
            raise TimeoutException(error_msg) from e

    def scroll_down(self, amount: int = SCROLL_AMOUNT) -> None:
        logger.info(f"Scrolling down {amount}px")
        self.driver.execute_script(f"window.scrollBy(0, {amount});")
        time.sleep(SCROLL_PAUSE_TIME)

    def scroll_to_element(self, element: WebElement) -> None:
        logger.info("Scrolling to element")
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
        time.sleep(0.5) #for scroll to be visible when running tests in headed mode

    def wait_for_page_load(self, timeout: int = TIMEOUT_MEDIUM) -> None:
        logger.info("Waiting for page load")
        self.waits.wait_for_page_load(timeout)

    def take_screenshot(self, name: str) -> str:
        logger.info(f"Capturing screenshot: {name}")
        filepath = self.screenshot_helper.capture_screenshot(self.driver, name)
        return str(filepath)

    def get_current_url(self) -> str:
        return self.driver.current_url
