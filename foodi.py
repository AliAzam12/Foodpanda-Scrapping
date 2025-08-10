from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# File paths
chrome_driver_path = "C:/chromedriver-win64/chromedriver.exe"  # Path to chromedriver.exe
chrome_binary_path = "C:/Program Files/Google/Chrome/Application/chrome.exe"  # Path to Chrome browser

# Setup ChromeDriver Service and Options
service = Service(chrome_driver_path)
options = Options()
options.binary_location = chrome_binary_path
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

# Initialize WebDriver
driver = webdriver.Chrome(service=service, options=options)

try:
    # Open FoodPanda website
    print("Opening FoodPanda website...")
    driver.get("https://www.foodpanda.pk/")
    wait = WebDriverWait(driver, 20)  # Wait for up to 20 seconds for elements

    # Click the location button
    print("Waiting for location button...")
    location_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(@data-testid, 'locationButton')]"))
    )
    location_button.click()
    print("Location button clicked.")

    # Enter the location into the search box
    print("Waiting for location search box...")
    search_box = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[contains(@aria-label, 'Search for your location')]"))
    )
    search_box.clear()
    search_box.send_keys("Peshawar")
    print("Typed 'Peshawar' in the search box.")
    time.sleep(2)  # Allow suggestions to load

    # Select the first suggestion
    print("Waiting for location suggestions...")
    suggestions = wait.until(
        EC.presence_of_all_elements_located((By.XPATH, "//li[@role='option']"))
    )
    if suggestions:
        suggestions[0].click()
        print("Selected the first suggestion for 'Peshawar'.")
    else:
        print("No suggestions available for 'Peshawar'. Exiting.")
        exit()

    # Wait for restaurants to load
    print("Waiting for restaurants to load...")
    wait.until(
        EC.presence_of_all_elements_located((By.XPATH, "//div[contains(@class, 'vendor-tile')]"))
    )
    print("Restaurants loaded. Scraping data...")

    # Scrape restaurant details
    restaurants = driver.find_elements(By.XPATH, "//div[contains(@class, 'vendor-tile')]")
    if not restaurants:
        print("No restaurants found!")
    for restaurant in restaurants:
        try:
            # Extract restaurant name
            name = restaurant.find_element(By.XPATH, ".//h2").text
            # Extract rating (if available)
            try:
                rating = restaurant.find_element(By.XPATH, ".//div[contains(@class, 'rating')]").text
            except:
                rating = "No rating available"
            # Print results
            print(f"Restaurant: {name}")
            print(f"Rating: {rating}")
            print("-" * 40)
        except Exception as e:
            print(f"Error scraping a restaurant: {e}")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    driver.quit()
