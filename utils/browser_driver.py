"""Browser driver wrapper for Selenium."""
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.logger import logger


class BrowserDriver:
    """Selenium browser driver wrapper."""

    def __init__(self):
        self.headless = os.getenv("HEADLESS_BROWSER", "true").lower() == "true"
        self.timeout = int(os.getenv("BROWSER_TIMEOUT", 30))
        self.driver = None

    def init_driver(self):
        """Initialize Chrome webdriver."""
        try:
            options = webdriver.ChromeOptions()
            
            if self.headless:
                options.add_argument("--headless")
            
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            options.add_argument("--start-maximized")
            options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
            
            self.driver = webdriver.Chrome(options=options)
            self.driver.set_page_load_timeout(self.timeout)
            logger.info("Browser driver initialized successfully")
            return self.driver
        except Exception as e:
            logger.error(f"Failed to initialize browser driver: {str(e)}")
            raise

    def scroll_page(self, pause_time: float = 2, max_scrolls: int = 5):
        """Auto-scroll page to load dynamic content."""
        if not self.driver:
            logger.error("Driver not initialized")
            return
        
        try:
            scroll_count = 0
            last_height = self.driver.execute_script("return document.body.scrollHeight")
            
            while scroll_count < max_scrolls:
                # Scroll down
                self.driver.execute_script("window.scrollBy(0, window.innerHeight);")
                time.sleep(pause_time)
                
                # Check new height
                new_height = self.driver.execute_script("return document.body.scrollHeight")
                if new_height == last_height:
                    logger.info(f"Page fully scrolled after {scroll_count} scrolls")
                    break
                
                last_height = new_height
                scroll_count += 1
                logger.debug(f"Scroll {scroll_count}/{max_scrolls} completed")
        except Exception as e:
            logger.error(f"Error during page scrolling: {str(e)}")

    def get_page_source(self) -> str:
        """Get current page HTML source."""
        if not self.driver:
            return ""
        return self.driver.page_source

    def find_elements(self, selector: str, by=By.CSS_SELECTOR):
        """Find elements by selector."""
        if not self.driver:
            return []
        try:
            wait = WebDriverWait(self.driver, self.timeout)
            elements = wait.until(EC.presence_of_all_elements_located((by, selector)))
            return elements
        except TimeoutException:
            logger.warning(f"Timeout finding elements with selector: {selector}")
            return []

    def find_element_text(self, selector: str, by=By.CSS_SELECTOR) -> str:
        """Find single element and get text."""
        if not self.driver:
            return ""
        try:
            element = self.driver.find_element(by, selector)
            return element.text.strip()
        except NoSuchElementException:
            return ""

    def navigate(self, url: str) -> bool:
        """Navigate to URL."""
        if not self.driver:
            logger.error("Driver not initialized")
            return False
        try:
            self.driver.get(url)
            logger.info(f"Navigated to {url}")
            return True
        except Exception as e:
            logger.error(f"Failed to navigate to {url}: {str(e)}")
            return False

    def close(self):
        """Close browser driver."""
        if self.driver:
            self.driver.quit()
            logger.info("Browser driver closed")


browser = BrowserDriver()
