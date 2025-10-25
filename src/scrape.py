# pip3 install undetected-chromedriver
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import json
import time
import os

def scrape():
    USER_DATA_DIR = os.path.expanduser("~/tesla_chrome_profile")
    os.makedirs(USER_DATA_DIR, exist_ok=True)

    options = uc.ChromeOptions()
    options.add_argument("--headless=new")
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
    driver = uc.Chrome(options=options)

    #driver = uc.Chrome()

    driver.get("https://www.tesla.com/inventory/used/mx?PaymentType=cash")
    time.sleep(5)
    original_window = driver.current_window_handle

    api_url = "https://www.tesla.com/inventory/api/v4/inventory-results?query=%7B%22query%22%3A%7B%22model%22%3A%22mx%22%2C%22condition%22%3A%22used%22%2C%22options%22%3A%7B%22Year%22%3A%5B2023%2C2024%5D%2C%22PAINT%22%3A%5B%22RED%22%2C%22BLACK%22%2C%22BLUE%22%2C%22SILVER%22%5D%2C%22CABIN_CONFIG%22%3A%5B%22SIX%22%5D%7D%2C%22arrangeby%22%3A%22Price%22%2C%22order%22%3A%22asc%22%2C%22market%22%3A%22US%22%2C%22language%22%3A%22en%22%2C%22super_region%22%3A%22north%20america%22%2C%22PaymentType%22%3A%22cash%22%2C%22paymentRange%22%3A%2229000%2C72000%22%2C%22Odometer%22%3A%225000%2C99000%22%2C%22lng%22%3A-84.3024%2C%22lat%22%3A34.0779%2C%22zip%22%3A%2230009%22%2C%22range%22%3A0%2C%22region%22%3A%22GA%22%7D%2C%22offset%22%3A0%2C%22count%22%3A24%2C%22outsideOffset%22%3A0%2C%22outsideSearch%22%3Afalse%2C%22isFalconDeliverySelectionEnabled%22%3Afalse%2C%22version%22%3Anull%7D"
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