import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage
from config.settings import TIMEOUT_LONG, TIMEOUT_PAGE_LOAD, TIMEOUT_MEDIUM

logger = logging.getLogger(__name__)


class StreamerPage(BasePage):

    VIDEO_PLAYER_LOCATORS = [
        (By.CSS_SELECTOR, "video"),
        (By.CSS_SELECTOR, "[data-a-target='player-overlay']"),
    ]

    CHANNEL_NAME_LOCATORS = [
        (By.CSS_SELECTOR, "[data-a-target='stream-title']"),
    ]

    CHANNEL_LOGO = (By.CSS_SELECTOR, 'img[class*="tw-image tw-image-avatar"]')

    FOLLOW_BUTTON = (By.CSS_SELECTOR, 'main [class*="stream-info-overlay"] div[data-a-target="tw-core-button-label-text"] ')

    SHOW_PLAYER_CONTROLS = (By.CSS_SELECTOR, 'main [class*="toggleControls"] div[data-a-target="tw-core-button-label-text"]')

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def _wait_for_any_element(self, locators: list, timeout: int) -> bool:
        logger.info(f"Waiting for any element from {len(locators)} locators")
        for locator in locators:
            try:
                self.wait_for_element(locator, timeout=timeout // len(locators))
                logger.info(f"Element found: {locator}")
                return True
            except Exception:
                continue

        logger.warning("No elements found from locator list")
        return False

    def verify_streamer_components(self, timeout: int = TIMEOUT_MEDIUM) -> None:
        logger.info("Verifying streamer page components")
        
        self.verify_element("Channel Logo", self.CHANNEL_LOGO, "visible", timeout)
        self.verify_element("Follow Button", self.FOLLOW_BUTTON, "visible", timeout)
        self.verify_element("Show Player Controls", self.SHOW_PLAYER_CONTROLS, "present", timeout)

        logger.info("Streamer page components verified successfully")

    def wait_and_capture_screenshot(self, screenshot_name: str = "streamer_page") -> str:
        logger.info("Waiting for streamer page to load")
        self.wait_for_page_load(TIMEOUT_PAGE_LOAD)

        all_locators = self.VIDEO_PLAYER_LOCATORS + self.CHANNEL_NAME_LOCATORS
        self._wait_for_any_element(all_locators, TIMEOUT_LONG)

        screenshot_path = self.take_screenshot(screenshot_name)
        logger.info(f"Screenshot captured: {screenshot_path}")

        return screenshot_path
