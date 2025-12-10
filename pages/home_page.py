import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage
from config.settings import BASE_URL, TIMEOUT_PAGE_LOAD, TIMEOUT_MEDIUM

logger = logging.getLogger(__name__)


class HomePage(BasePage):
    BROWSE_BUTTON_LOCATORS = [
        (By.CSS_SELECTOR, '[id="root"] a[href="/directory"] [class*="tw-svg"]'),

        (By.CSS_SELECTOR, "a[href='/directory']"),

        (By.XPATH, "//a[@href='/directory']"),
    ]
    BOTTOM_MENU_LOCATOR = (By.CSS_SELECTOR, "div[class*='ScTransitionBase']")   
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def navigate_to_home(self) -> None:
        logger.info(f"Navigating to: {BASE_URL}")
        self.driver.get(BASE_URL)
        self.wait_for_page_load(TIMEOUT_PAGE_LOAD)
        self.waits.wait_for_element_visible(self.BOTTOM_MENU_LOCATOR,TIMEOUT_MEDIUM)
        logger.info("Home page loaded with bottom menu visible")

    def navigate_to_browse(self) -> None:
        logger.info("Navigating to Browse page")
        browse_locator = self._find_browse_button()
        self.click_element(browse_locator, TIMEOUT_MEDIUM)
        logger.info("Browse button clicked")
        self.wait_for_directory_page_load()
        logger.info("Successfully navigated to Browse page")

    def wait_for_directory_page_load(self) -> None:
        logger.info("Waiting for directory page to load")
        self.wait_for_page_load(TIMEOUT_PAGE_LOAD)
        current_url = self.get_current_url()
        if "/directory" not in current_url:
            logger.warning(f"Expected /directory in URL, got: {current_url}")

        if not self.is_search_input_available():
            raise Exception("Search input field not available after navigating to directory page")

        logger.info("Directory page loaded successfully with search input available")

    def is_search_input_available(self) -> bool:
        from pages.search_page import SearchPage
        for locator in SearchPage.SEARCH_INPUT_LOCATORS:
            if self.is_element_present(locator):
                logger.info(f"Search input field found using: {locator}")
                return True
        return False

    def _find_browse_button(self) -> tuple:
        for locator in self.BROWSE_BUTTON_LOCATORS:
            if self.is_element_present(locator):
                logger.info(f"Browse button found using: {locator}")
                return locator

        error_msg = "Browse button not found with any locator strategy"
        logger.error(error_msg)
        raise Exception(error_msg)

    