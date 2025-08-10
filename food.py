from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.proxy import Proxy, ProxyType
import time

# File paths
chrome_driver_path = "C:/chromedriver-win64/chromedriver.exe"  # Path to chromedriver.exe
chrome_binary_path = "C:/Program Files/Google/Chrome/Application/chrome.exe"  # Path to Chrome browser

def scrape_foodpanda():
    # Set up Chrome options
    chrome_options = Options()
    chrome_options.binary_location = chrome_binary_path  # Set Chrome binary path
    chrome_options.add_argument("--start-maximized")  # Start browser maximized
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")  # Bypass detection
    chrome_options.add_argument("--headless")  # Run in headless mode (optional)
    chrome_options.add_argument("--disable-gpu")  # Disable GPU for headless mode

    # Set up proxy (optional, remove this block if not needed)
    proxy = Proxy()
    proxy.proxy_type = ProxyType.MANUAL
    proxy.http_proxy = "http://pcB0XgDXsQ:PC_1BSPIt2XbN7Rapgnd@proxy-us.proxy-cheap.com:5959"
    proxy.ssl_proxy = "http://pcB0XgDXsQ:PC_1BSPIt2XbN7Rapgnd@proxy-us.proxy-cheap.com:5959"

    # Add proxy settings to Chrome options
    chrome_options.add_argument(f"--proxy-server={proxy.http_proxy}")

    # Set up Chrome WebDriver
    service = Service(chrome_driver_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        # Navigate to the Foodpanda page
        driver.get("https://www.foodpanda.pk/city/peshawar")
        
        # Wait for the page to load
        wait = WebDriverWait(driver, 30)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.container.vendors-section")))

        # Extract restaurant elements
        restaurants = driver.find_elements(By.CSS_SELECTOR, 
            "div.container.vendors-section > div > div.box-flex.content-container.ai-center"
        )
        
        # Iterate through the results and print restaurant details
        for index, restaurant in enumerate(restaurants):
            print(f"Restaurant {index + 1}: {restaurant.text}")
    
    except Exception as e:
        print(f"Error: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    scrape_foodpanda()


