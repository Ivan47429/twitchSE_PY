# Twitch Mobile Testing Framework

## Demo

![Test Automation Demo](multimedia/twitch%20gif.gif)



A Python + Selenium test automation framework for Twitch mobile web application using the Page Object Model design pattern.

##  Prerequisites

- **Python 3.10+** installed
- **Google Chrome** browser installed
- **Git** (optional, for version control)

##  Quick Start

### 1. Clone/Download the Project

```bash
cd Path-To-Your-Project
```

### 2. Create Virtual Environment
```
python -m venv .venv
```
# Windows actiavate cmd
```
.\.venv\Scripts\activate
```

# Windows actiavate PowerShell
```
.\.venv\Scripts\Activate.ps1
```

# macOS/Linux create & actiavate
create:
```
python3 -m venv .venv
```
activate:
```
source .venv/bin/activat
```

You should see `(venv)` prefix in your terminal when activated.

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `selenium` - Browser automation
- `pytest` - Test framework
- `pytest-html` - HTML test reports
- `webdriver-manager` - Automatic ChromeDriver management (no manual setup needed!)

### 4. Run Tests

**Run all tests:**
```bash
pytest
```

**Run with detailed output:**
```bash
pytest -v
```

**Run with HTML report:**
```bash
pytest --html=reports/report.html
```

**Run specific test:**
```bash
pytest tests/test_twitch_search.py
```

**Run in headed mode (see browser):**
```bash
pytest -v --headed
```

##  Test Scenario

The framework tests the following flow on Twitch mobile (https://m.twitch.tv/):

1. ✅ Navigate to Twitch mobile
2. ✅ Navigate to Browse page
3. ✅ Search for "StarCraft II"
4. ✅ Scroll down 2 times
5. ✅ Select a live streamer
6. ✅ **Verify page components** (logo, follow button, controls)
7. ✅ Take screenshot

##  Key Features

### Page Object Model
- Clear separation between test logic and page interactions
- Reusable page methods
- Easy to maintain when UI changes

### Smart Waits
- Explicit waits for elements (no hard sleeps)
- Custom wait conditions
- Retry mechanisms for stability

### Element Verification
```python
# Verify elements with different conditions
streamer_page.verify_element("Login Button", locator, "clickable")
streamer_page.verify_element("Logo", locator, "visible")
streamer_page.verify_element("Hidden Input", locator, "present")
```

### Mobile Emulation
- Chrome mobile emulator with realistic device settings
- Configurable viewport and user agent

### Automatic Screenshots
- Screenshots on test completion
- Screenshots on test failure (via pytest fixture)
- Saved to `screenshots/` directory

##  Configuration

Edit `config/settings.py` to customize:

```python
# Timeouts (in seconds)
TIMEOUT_SHORT = 5
TIMEOUT_MEDIUM = 10
TIMEOUT_LONG = 15

# Mobile device settings
MOBILE_WIDTH = 375
MOBILE_HEIGHT = 812

# Scroll behavior
SCROLL_AMOUNT = 500
SCROLL_PAUSE_TIME = 1.0
```

##  Viewing Reports

After running tests with `--html` flag:

```bash
pytest --html=reports/report.html
```

Open `reports/report.html` in your browser to see:
- Test results summary
- Pass/fail status
- Execution time
- Screenshots (if captured)
- Detailed logs

##  Troubleshooting

### "ChromeDriver not found"
**Solution:** The framework uses `webdriver-manager` which downloads ChromeDriver automatically on first run. Just make sure Chrome browser is installed.

### "Element not found" errors
**Solution:** Twitch's UI changes frequently. Check `pages/` files and update locators if needed.

### Tests running too fast/slow
**Solution:** Adjust timeout values in `config/settings.py`

##  Writing New Tests

### 1. Create a new test file
```python
# tests/test_new_feature.py
import pytest
from pages.home_page import HomePage

@pytest.mark.smoke
def test_new_feature(driver):
    home_page = HomePage(driver)
    home_page.navigate_to_home()
    # Your test steps here...
```

### 2. Add new page objects
```python
# pages/new_page.py
from pages.base_page import BasePage

class NewPage(BasePage):
    BUTTON_LOCATOR = (By.ID, "my-button")

    def click_button(self):
        self.click_element(self.BUTTON_LOCATOR)
```

### 3. Use verification methods
```python
# Verify elements are displayed
new_page.verify_element("Submit Button", new_page.SUBMIT_BTN, "clickable")
new_page.verify_element("Error Message", new_page.ERROR_MSG, "visible")
```

## Useful Commands

```bash
# Run only smoke tests
pytest -m smoke

# Run with verbose output + HTML report
pytest -v --html=reports/report.html

# Run specific test by name
pytest -k "test_search_starcraft"

# Run with print statements visible
pytest -v -s

# Stop on first failure
pytest -x

# Run last failed tests only
pytest --lf
```

## Best Practices

1. **Always activate virtual environment** before running tests
2. **Keep locators updated** when Twitch UI changes
3. **Use descriptive test names** that explain what's being tested
4. **Don't use hard sleeps** - use explicit waits instead
5. **Review screenshots** after test runs to verify behavior
6. **Update timeouts** if tests are flaky due to slow loading
