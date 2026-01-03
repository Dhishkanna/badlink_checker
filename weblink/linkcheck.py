import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# csv_file = "C:/Users/Admin/PycharmProjects/badlink_check/weblink/linkcheck.csv"
csv_file2 = "C:/Users/Admin/PycharmProjects/badlink_check/weblink/linkcheck.xls"


df = pd.read_csv(csv_file)

driver = None

try:

    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=service, options=options)


    for index, row in df.iterrows():
        url = row["Link"]
        try:
            print(f"Opening: {url}")
            driver.get(url)
            time.sleep(4)
        except Exception as e:
            print(f"Error opening {url}: {e}")

except Exception as main_error:
    print(f"Error before driver started: {main_error}")

finally:

    if driver:
        driver.quit()
        print("Browser closed successfully.")
    else:
        print("Driver was never created.")
