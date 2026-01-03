import time
import os
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


csv_file = "C:/Users/Admin/PycharmProjects/badlink_check/weblink/linkchecker.csv"             #oldfile  work
# csv_file = "C:/Users/Admin/PycharmProjects/badlink_check/weblink/linkcheck.xlsx"
screenshot_folder = "C:/Users/Admin/PycharmProjects/badlink_check/weblink/screenshotsone/"


os.makedirs(screenshot_folder, exist_ok=True)


df = pd.read_csv(csv_file)


results = []

driver = None

try:

    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=service, options=options)


    for index, row in df.iterrows():
        url = row["Link"]
        status = "Unknown"
        screenshot_path = ""
        try:
            print(f"Opening {url} ...")
            driver.get(url)
            time.sleep(3)  # wait for page to load


            filename = f"screenshot_{index+1}.png"
            screenshot_path = os.path.join(screenshot_folder, filename)
            driver.save_screenshot(screenshot_path)
            status = "Success"


            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)  # wait for any lazy-loaded elements



        except Exception as e:
            status = f"Error: {e}"
            print(status)

        results.append({
            "Link": url,
            "Status": status,
            "Screenshot": screenshot_path
        })

except Exception as main_error:
    print(f"Error initializing driver: {main_error}")

finally:
    if driver:
        driver.quit()
        print("Browser closed.")


results_df = pd.DataFrame(results)

html_file = "C:/Users/Admin/PycharmProjects/badlink_check/weblink/link_report.html"

results_df["Screenshot"] = results_df["Screenshot"].apply(
    lambda x: f'<img src="{x}" width="1200">' if x else ""
)

results_df.to_html(html_file, index=False, escape=False)
print(f"HTML report saved: {html_file}")
