from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

def get_page_with_selenium(url: str, wait_seconds: int = 3) -> str:
    """Load a page in headless Chrome and return its rendered HTML."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1440,1000")
    driver = webdriver.Chrome(options=options)
    try:
        driver.get(url)
        WebDriverWait(driver, wait_seconds).until(
            lambda browser: browser.execute_script("return document.readyState") == "complete"
        )
        return driver.page_source
    finally:
        driver.quit()
