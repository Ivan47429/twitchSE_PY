"""
Configuration settings for the test framework
"""
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"

# Ensure directories exist
SCREENSHOTS_DIR.mkdir(exist_ok=True)

# Test URL
BASE_URL = "https://m.twitch.tv/"

# Mobile Device Configuration
MOBILE_EMULATION = {
    "deviceMetrics": {
        "width": 375,
        "height": 812,
        "pixelRatio": 3.0
    },
    "userAgent": (
        "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) "
        "AppleWebKit/605.1.15 (KHTML, like Gecko) "
        "Version/16.0 Mobile/15E148 Safari/604.1"
    )
}

# Timeout configurations (in seconds)
TIMEOUT_SHORT = 5
TIMEOUT_MEDIUM = 10
TIMEOUT_LONG = 20
TIMEOUT_PAGE_LOAD = 30

# Scroll configuration
SCROLL_PAUSE_TIME = 1.5  # Seconds to wait after scrolling
SCROLL_AMOUNT = 500  # Pixels to scroll

# Screenshot configuration
SCREENSHOT_ON_FAILURE = True
SCREENSHOT_FORMAT = "PNG"

# Retry configuration
MAX_RETRIES = 3
RETRY_DELAY = 1  # Seconds between retries

# Browser configuration
HEADLESS_MODE = False  # Set to True for CI/CD
CHROME_BINARY_PATH = None  # Set if Chrome is in non-standard location
