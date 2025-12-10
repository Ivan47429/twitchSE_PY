import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from config.settings import TIMEOUT_MEDIUM, TIMEOUT_LONG, TIMEOUT_SHORT

logger = logging.getLogger(__name__)


class SearchPage(BasePage):
    SEARCH_INPUT_LOCATORS = [
        (By.CSS_SELECTOR, "input[type='search']"),
        (By.CSS_SELECTOR, "input[placeholder*='Search']"),
        (By.CSS_SELECTOR, "input[aria-label*='Search']"),
    ]

    CHANNEL_CARD_LOCATORS = [
        (By.CSS_SELECTOR, "button.tw-link"),        # Primary: channel buttons
        (By.CSS_SELECTOR, "a.tw-link"),             # Alternative: channel links
        (By.CSS_SELECTOR, "img.tw-image"),          # Fallback: channel images
    ]

    LIVE_CHANNEL_LOCATOR = (By.CSS_SELECTOR, "main section button")


    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def enter_search_query(self, query: str) -> None:
        logger.info(f"Entering search query: '{query}'")
        search_input_locator = self._find_search_input()
        self.input_text_and_submit(search_input_locator, query)
        logger.info("Search submitted")

    def wait_for_search_results(self, timeout: int = TIMEOUT_MEDIUM) -> None:
        logger.info("Waiting for search results to load")
        for i, locator in enumerate(self.CHANNEL_CARD_LOCATORS):
            try:
                wait_time = timeout if i == 0 else TIMEOUT_SHORT
                cards = self.waits.wait_for_elements_present(locator, timeout=wait_time)
                if cards:
                    logger.info(f"Found {len(cards)} search results")
                    return

            except TimeoutException:
                logger.debug(f"Locator {locator} timed out after {wait_time}s")
                continue

        error_msg = f"No search results found within timeout. URL: {self.driver.current_url}"
        logger.error(error_msg)
        raise TimeoutException(error_msg)

    def scroll_results(self, times: int = 1) -> None:
        logger.info(f"Scrolling search results {times} time(s)")
        for i in range(times):
            self.scroll_down()
            logger.info(f"Scroll {i + 1}/{times} completed")

    def click_first_streamer_with_live_cast(self) -> None:
        logger.info("Selecting first live streamer")
        streamer = self.waits.wait_for_element_present(
            self.LIVE_CHANNEL_LOCATOR,
            timeout=TIMEOUT_MEDIUM
        )

        if not streamer:
            raise Exception("No streamers found in search results")

        self.scroll_to_element(streamer)
        self.click_element(streamer)
        logger.info("Clicked first streamer")

    def _find_search_input(self) -> tuple:
        for locator in self.SEARCH_INPUT_LOCATORS:
            if self.is_element_present(locator):
                logger.info(f"Search input found using: {locator}")
                return locator

        error_msg = "Search input not found with any locator strategy"
        logger.error(error_msg)
        raise Exception(error_msg)
