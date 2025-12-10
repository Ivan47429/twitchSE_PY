"""
WebDriver factory for creating configured browser instances
"""
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config.settings import (
    MOBILE_EMULATION,
    HEADLESS_MODE,
    CHROME_BINARY_PATH,
    TIMEOUT_PAGE_LOAD
)

logger = logging.getLogger(__name__)


class DriverFactory:
    """Factory class for creating WebDriver instances with proper configuration"""

    @staticmethod
    def create_chrome_driver() -> webdriver.Chrome:
        """
        Create and configure Chrome WebDriver with mobile emulation

        Returns:
            webdriver.Chrome: Configured Chrome WebDriver instance
        """
        logger.info("Initializing Chrome WebDriver with mobile emulation")

        # Chrome options
        chrome_options = Options()

        # Mobile emulation configuration (REQUIRED)
        chrome_options.add_experimental_option("mobileEmulation", MOBILE_EMULATION)
        logger.info(f"Mobile emulation: {MOBILE_EMULATION['deviceMetrics']['width']}x"
                   f"{MOBILE_EMULATION['deviceMetrics']['height']}")

        # Headless mode
        if HEADLESS_MODE:
            chrome_options.add_argument("--headless=new")
            logger.info("Running in headless mode")

        # Stability arguments
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")

        # Set custom Chrome binary path if specified
        if CHROME_BINARY_PATH:
            chrome_options.binary_location = CHROME_BINARY_PATH
            logger.info(f"Using Chrome binary: {CHROME_BINARY_PATH}")

        # Suppress ChromeDriver logging noise
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])

        try:
            # Use webdriver-manager to automatically manage ChromeDriver
            logger.info("Installing/updating ChromeDriver via webdriver-manager")
            driver_path = ChromeDriverManager().install()

            # Ensure we have the actual chromedriver executable, not THIRD_PARTY_NOTICES
            from pathlib import Path
            driver_path_obj = Path(driver_path)
            if not driver_path_obj.name.endswith('.exe'):
                # webdriver-manager sometimes returns the directory or wrong file
                # Find the actual chromedriver.exe in the directory
                driver_dir = driver_path_obj.parent if driver_path_obj.is_file() else driver_path_obj
                chromedriver_exe = None

                # Search for chromedriver.exe in the directory and subdirectories
                for exe_file in driver_dir.rglob('chromedriver.exe'):
                    chromedriver_exe = exe_file
                    break

                if chromedriver_exe and chromedriver_exe.exists():
                    driver_path = str(chromedriver_exe)
                else:
                    raise FileNotFoundError(f"Could not find chromedriver.exe in {driver_dir}")

            logger.info(f"Using ChromeDriver at: {driver_path}")

            service = Service(driver_path)

            # Create driver instance
            driver = webdriver.Chrome(service=service, options=chrome_options)

            # Set page load timeout
            driver.set_page_load_timeout(TIMEOUT_PAGE_LOAD)

            logger.info("Chrome WebDriver initialized successfully")
            return driver

        except ValueError as e:
            logger.error(f"ChromeDriver version compatibility issue: {e}")
            logger.error("Try manually clearing webdriver-manager cache: ~/.wdm folder")
            raise
        except ConnectionError as e:
            logger.error(f"Network error while downloading ChromeDriver: {e}")
            logger.error("Check internet connection and try again")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize Chrome WebDriver: {e}")
            raise

    @staticmethod
    def quit_driver(driver: webdriver.Chrome) -> None:
        """
        Safely quit the WebDriver instance

        Args:
            driver: WebDriver instance to quit
        """
        if driver:
            try:
                driver.quit()
                logger.info("WebDriver quit successfully")
            except Exception as e:
                logger.warning(f"Error while quitting driver: {e}")
