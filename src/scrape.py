# pip3 install undetected-chromedriver
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import json
import time
import os

def load_api_url():
    api_url_path = os.path.join(os.path.dirname(__file__), 'api_url.txt')
    try:
        with open(api_url_path, 'r') as f:
            return f.read().strip()
    except FileNotFoundError:
        print(f"Error: api_url.txt not found at {api_url_path}")
        return None
    except Exception as e:
        print(f"Error reading api_url.txt: {e}")
        return None

def scrape():
    USER_DATA_DIR = os.path.expanduser("~/tesla_chrome_profile")
    os.makedirs(USER_DATA_DIR, exist_ok=True)

    options = uc.ChromeOptions()
    #options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-infobars")
    options.add_argument("--start-maximized")
    options.add_argument("--window-size=2880,1864")
    options.add_argument(f"--user-data-dir={USER_DATA_DIR}")
    ua = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_17) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/141.0.0.0 Safari/537.36")
    options.add_argument(f"--user-agent={ua}")
    driver = uc.Chrome(version_main=145, options=options)

    driver.get("https://www.tesla.com/inventory/used/mx?PaymentType=cash")
    time.sleep(5)
    original_window = driver.current_window_handle

    api_url = load_api_url()
    if not api_url:
        driver.quit()
        return None
    
    driver.switch_to.new_window('tab')
    driver.get(api_url)
    time.sleep(1)


    json_text = driver.find_element(By.TAG_NAME, "pre").text
    data = json.loads(json_text)
    #time.sleep(1)


    with open("src/tesla_inventory.json", "w") as f:
        json.dump(data, f, indent=2)

    print("JSON saved!")
    #print("Preview:", json.dumps(data, indent=2)[:500])


    #input("Press Enter to quit the browser...")

    driver.quit()

if __name__ == "__main__":
    scrape()