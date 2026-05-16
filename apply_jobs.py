from selenium.webdriver.firefox.service import Service
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.firefox_profile import FirefoxProfile
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from gemini_api import bard_flash_response
import time
import csv

driver_path = "C:\\geckodriver\\geckodriver.exe"
binary = "C:\\Program Files\\Mozilla Firefox\\firefox.exe"
profile_path = "C:\\Users\\user\\AppData\\Roaming\\Mozilla\\Firefox\\Profiles\\h2kb8dwz.default-release"

service = Service(driver_path)
options = Options()
options.binary_location = binary
profile = FirefoxProfile(profile_path)
options.profile = profile
driver = webdriver.Firefox(service=service, options=options)

wait = WebDriverWait(driver, 10)
time.sleep(3)

csv_file = "jobs.csv"
maxcount = 500
applied = 0
failed = 0
skipped = 0

# Updated Apply button selectors for current Naukri UI
APPLY_BUTTON_SELECTORS = [
    "//*[text()='Apply']",
    "//*[text()='Apply Now']",
    "//button[contains(@class,'apply-button')]",
    "//button[contains(text(),'Apply')]",
    "//*[contains(@class,'apply-btn')]",
    "//a[contains(text(),'Apply')]",
]

def find_apply_button(driver):
    for selector in APPLY_BUTTON_SELECTORS:
        try:
            btn = WebDriverWait(driver, 2).until(
                EC.element_to_be_clickable((By.XPATH, selector))
            )
            return btn
        except:
            continue
    return None

def is_already_applied(driver):
    try:
        if driver.find_elements(By.ID, "already-applied"):
            return True
        if driver.find_elements(By.XPATH, "//*[contains(text(),'already applied')]"):
            return True
        if driver.find_elements(By.XPATH, "//*[contains(@class,'already-applied')]"):
            return True
    except:
        pass
    return False

def is_expired_or_external(driver):
    try:
        if driver.find_elements(By.XPATH, "//*[contains(@class, 'styles_alert-message-text__')]"):
            return True
        if driver.find_elements(By.ID, "company-site-button"):
            return True
        if driver.find_elements(By.CLASS_NAME, "jdContainer"):
            return True
    except:
        pass
    return False

def is_success(driver):
    try:
        success = driver.find_elements(By.XPATH,
            "//span[contains(@class,'apply-message') and contains(text(),'successfully applied')]")
        if success:
            return True
        green = driver.find_elements(By.XPATH,
            "//div[contains(@class,'apply-status-header') and contains(@class,'green')]")
        if green:
            return True
    except:
        pass
    return False

print(f"\n{'='*60}")
print(f"JobSailor Starting - Max Applications: {maxcount}")
print(f"{'='*60}\n")

with open(csv_file, 'r') as file:
    joblinks = list(csv.reader(file))

total = len(joblinks)
print(f"Total job links loaded: {total}\n")

for idx, i in enumerate(joblinks):
    if not i or not i[0].strip():
        continue

    if applied >= maxcount:
        print(f"\n✅ Reached max application limit of {maxcount}. Stopping.")
        break

    job_url = f"https://www.naukri.com{i[0].strip()}"
    print(f"\n[{idx+1}/{total}] Opening: {i[0].strip()[:60]}...")

    try:
        driver.get(job_url)
        time.sleep(3)
    except Exception as e:
        print(f"  ❌ Failed to load page: {e}")
        failed += 1
        continue

    # Skip checks
    if is_already_applied(driver):
        print(f"  ⏭️  Already applied - skipping")
        skipped += 1
        continue

    if is_expired_or_external(driver):
        print(f"  ⏭️  Expired or external job - skipping")
        skipped += 1
        continue

    # Try to click Apply
    apply_btn = find_apply_button(driver)
    if not apply_btn:
        print(f"  ❌ No Apply button found - skipping")
        failed += 1
        continue

    try:
        driver.execute_script("arguments[0].click();", apply_btn)
        time.sleep(2)
    except Exception as e:
        print(f"  ❌ Could not click Apply: {e}")
        failed += 1
        continue

    # Check immediate success
    if is_success(driver):
        print(f"  ✅ Successfully applied!")
        applied += 1
        continue

    # Handle application questions loop with max retries
    status = True
    max_retries = 15
    retry_count = 0

    while status and retry_count < max_retries:
        retry_count += 1

        if is_success(driver):
            print(f"  ✅ Successfully applied!")
            applied += 1
            status = False
            break

        # Try radio buttons
        try:
            radio_buttons = WebDriverWait(driver, 2).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".ssrc__radio-btn-container"))
            )
            question = driver.find_element(By.XPATH, "//li[contains(@class,'botItem')]/div/div/span").text
            print(f"  ❓ Question: {question}")

            options_list = []
            for index, button in enumerate(radio_buttons, start=1):
                label = button.find_element(By.CSS_SELECTOR, "label")
                value = button.find_element(By.CSS_SELECTOR, "input").get_attribute("value")
                options_list.append(f"{index}. {label.text} (Value: {value})")

            options_str = "\n".join(options_list)
            user_input_message = f"{question}\n{options_str}"
            selected_option = int(bard_flash_response(user_input_message))

            selected_button = radio_buttons[selected_option - 1].find_element(By.CSS_SELECTOR, "input")
            driver.execute_script("arguments[0].click();", selected_button)

            save_button = wait.until(EC.element_to_be_clickable(
                (By.XPATH, "/html/body/div[2]/div/div[1]/div[3]/div/div")))
            save_button.click()
            time.sleep(1)
            continue

        except Exception:
            pass

        # Try text input questions
        try:
            chat_list = WebDriverWait(driver, 2).until(
                EC.presence_of_element_located((By.XPATH, "//ul[contains(@id,'chatList_')]"))
            )
            li_elements = chat_list.find_elements(By.TAG_NAME, "li")

            if li_elements:
                last_question_text = li_elements[-1].text
                print(f"  ❓ Question: {last_question_text}")
                response = bard_flash_response(last_question_text)
                input_field = driver.find_element(By.XPATH, "//div[@class='textArea']")

                if response:
                    input_field.send_keys(response)
                else:
                    input_field.send_keys("3")

                time.sleep(1)
                save_button = wait.until(EC.element_to_be_clickable(
                    (By.XPATH, "/html/body/div[2]/div/div[1]/div[3]/div/div")))
                save_button.click()
                time.sleep(1)
            continue

        except Exception:
            pass

        # If nothing works after retries, mark as failed
        if retry_count >= max_retries:
            print(f"  ❌ Max retries reached - moving to next job")
            failed += 1
            status = False

    # Final success check
    if is_success(driver) and status:
        print(f"  ✅ Successfully applied!")
        applied += 1

print(f"\n{'='*60}")
print(f"JobSailor Finished!")
print(f"{'='*60}")
print(f"✅ Applied:  {applied}")
print(f"⏭️  Skipped:  {skipped}")
print(f"❌ Failed:   {failed}")
print(f"{'='*60}\n")

driver.quit()