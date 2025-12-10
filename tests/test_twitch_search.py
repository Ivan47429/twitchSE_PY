import logging
import pytest
from pathlib import Path
from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.streamer_page import StreamerPage
import time

logger = logging.getLogger(__name__)


@pytest.mark.mobile
class TestSearchFlow:
    
    @pytest.mark.smoke
    def test_search_starcraft_streamer(self, driver):
        logger.info("Starting Twitch StarCraft II search test")

        home_page = HomePage(driver)
        search_page = SearchPage(driver)
        streamer_page = StreamerPage(driver)

        # Step 1: Navigate to Twitch mobile
        logger.info("Step 1: Navigating to Twitch mobile")
        home_page.navigate_to_home()

        # Step 2: Navigate to Browse page
        logger.info("Step 2: Navigating to Browse page")
        home_page.navigate_to_browse()

        # Step 3: Input "StarCraft II"
        logger.info("Step 3: Entering search query 'StarCraft II'")
        search_page.enter_search_query("StarCraft II")
        search_page.wait_for_search_results()

        # Step 4: Scroll down 2 times
        logger.info("Step 4: Scrolling down 2 times")
        search_page.scroll_results(times=2)

        # Step 5: Select one streamer
        logger.info("Step 5: Selecting first streamer")
        search_page.click_first_streamer_with_live_cast()

        # Step 6: Verify streamer page components are displayed
        logger.info("Step 5.5: Verifying streamer components are displayed")
        streamer_page.verify_streamer_components()

        # Step 7: Wait for page load and take screenshot
        logger.info("Step 6: Waiting for streamer page load and capturing screenshot")
        screenshot_path = streamer_page.wait_and_capture_screenshot("starcraft_streamer")

        # Verification of screenshot
        logger.info(f"Screenshot saved to: {screenshot_path}")
        assert Path(screenshot_path).exists(), f"Screenshot not found at {screenshot_path}"

        logger.info("Test completed successfully")
