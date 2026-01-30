from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import requests

def fetch_page(url):
    """
    Fetch webpage content. Uses requests for simple URLs and APIs,
    Selenium for JavaScript-heavy pages like SAP Help Portal.
    """
    # Force Selenium for SAP Help Portal URLs (they need JavaScript)
    if 'help.sap.com' in url:
        print(f"SAP Help Portal detected - using Selenium for {url}")
    else:
        # Try simple HTTP request first (for APIs and simple pages)
        try:
            print(f"Loading page: {url}")
            response = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
            if response.status_code == 200:
                # If it's JSON or plain text, wrap it in basic HTML
                content_type = response.headers.get('Content-Type', '')
                if 'json' in content_type or 'text/plain' in content_type:
                    print(f"Fetched API response successfully")
                    return f"<html><body><pre>{response.text}</pre></body></html>"
                print(f"Fetched HTML response successfully")
                return response.text
        except Exception as e:
            print(f"Simple request failed: {e}, falling back to Selenium...")
    
    # Use Selenium for JavaScript-rendered content
    # Configure Chrome options for headless browsing
    chrome_options = Options()
    chrome_options.add_argument('--headless')  # Run in background
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1920,1080')
    
    # Initialize the Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        print(f"Loading page with Selenium: {url}")
        driver.get(url)
        
        # Wait for the main content to load (SAP Help Portal specific)
        # Wait up to 15 seconds for content to appear
        time.sleep(3)  # Give initial load time
        
        # Get the page source after JavaScript execution
        html = driver.page_source
        
        return html
        
    finally:
        driver.quit()
