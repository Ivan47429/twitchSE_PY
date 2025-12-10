import logging
from datetime import datetime
from pathlib import Path
from selenium.webdriver.remote.webdriver import WebDriver
from config.settings import SCREENSHOTS_DIR, SCREENSHOT_FORMAT

logger = logging.getLogger(__name__)


class ScreenshotHelper:

    @staticmethod
    def capture_screenshot(driver: WebDriver, test_name: str = "screenshot") -> Path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{test_name}_{timestamp}.{SCREENSHOT_FORMAT.lower()}"
        filepath = SCREENSHOTS_DIR / filename

        driver.save_screenshot(str(filepath))
        logger.info(f"Screenshot saved: {filepath}")

        return filepath

    @staticmethod
    def capture_failure_screenshot(driver: WebDriver, test_name: str) -> Path:
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"FAILED_{test_name}_{timestamp}.{SCREENSHOT_FORMAT.lower()}"
            filepath = SCREENSHOTS_DIR / filename

            driver.save_screenshot(str(filepath))
            logger.warning(f"Failure screenshot saved: {filepath}")

            return filepath
        except Exception as e:
            logger.error(f"Failed to capture failure screenshot: {e}")
            return None
