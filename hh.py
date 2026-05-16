from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import pandas as pd

# Setup driver
driver = webdriver.Chrome()

# Open Naukri
driver.get("https://www.naukri.com/")

time.sleep(3)

# Search for jobs (example: React Native Developer)
search_box = driver.find_element(By.CLASS_NAME, "suggestor-input")
search_box.send_keys("React Native Developer")

search_box.send_keys(Keys.RETURN)

time.sleep(5)

jobs = []

# Extract job cards
job_cards = driver.find_elements(By.CLASS_NAME, "srp-jobtuple-wrapper")

for job in job_cards:
    try:
        title = job.find_element(By.CLASS_NAME, "title").text
        company = job.find_element(By.CLASS_NAME, "comp-name").text
        location = job.find_element(By.CLASS_NAME, "locWdth").text
        experience = job.find_element(By.CLASS_NAME, "expwdth").text

        jobs.append({
            "Title": title,
            "Company": company,
            "Location": location,
            "Experience": experience
        })

    except:
        continue

# Save to CSV
df = pd.DataFrame(jobs)
df.to_csv("jobs.csv", index=False)

driver.quit()

print("✅ jobs.csv created")