import time, re, os, random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

def slow_type(element, text, delay=0.1):
    for ch in text:
        element.send_keys(ch)
        time.sleep(delay)

def wait_and_click(driver, by, value, timeout=15):
    btn = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable((by, value)))
    btn.click()
    return btn

def wait_and_type(driver, by, value, text, delay=0.1):
    el = WebDriverWait(driver, 15).until(EC.presence_of_element_located((by, value)))
    slow_type(el, text, delay)
    return el

def check_box(driver, label):
    el = driver.find_element(By.XPATH, f"//label[contains(text(),'{label}')]/..//button[@role='checkbox']")
    if el.get_attribute("aria-checked") == "false":
        el.click()

def fetch_otp_from_tempmail(driver, subject_keyword="Signup Confirm OTP", timeout=120):
    start_time = time.time()
    while time.time() - start_time < timeout:
        driver.refresh()
        time.sleep(25)
        try:
            messages = driver.find_elements(By.CSS_SELECTOR, "div.inbox-dataList ul li")
            for msg in messages:
                subject_div = msg.find_element(By.CSS_SELECTOR, "div.col-box.hidden-xs-sm")
                subject_text = subject_div.text.strip()
                if subject_keyword in subject_text:
                    print("Found OTP email, opening...")
                    subject_div.click()
                    time.sleep(3)
                    body_text = driver.find_element(By.CSS_SELECTOR, "div.inbox-data-content-intro").text
                    otp_match = re.search(r"\b\d{6}\b", body_text)
                    if otp_match:
                        otp_code = otp_match.group()
                        print("OTP found:", otp_code)
                        return otp_code
        except Exception as e:
            print("⚠️ Still waiting...", e)
            continue
    return None

# ==== 1. Launch browser and open Temp Mail ====
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://temp-mail.org/en/")
wait = WebDriverWait(driver, 40)

email_el = wait.until(EC.presence_of_element_located((By.ID, "mail")))
email_text = ""
for _ in range(20):
    email_text = email_el.get_attribute("value").strip()
    if email_text and "loading" not in email_text.lower():
        break
    time.sleep(1)

if not email_text or "loading" in email_text.lower():
    print("Email not generated properly.")
    driver.quit()
    exit()

temp_email = email_text
print("📧 Temporary Email:", temp_email)

# ==== 2. Open your signup site in new tab ====
driver.execute_script("window.open('https://authorized-partner.vercel.app/login', '_blank');")
driver.switch_to.window(driver.window_handles[1])
wait = WebDriverWait(driver, 20)

# ==== 3. Begin signup flow ====
driver.find_element(By.LINK_TEXT, "Sign Up").click()
time.sleep(1)
wait.until(EC.element_to_be_clickable((By.ID, "remember"))).click()
driver.find_element(By.XPATH, "//button[text()='Continue']").click()

wait.until(EC.presence_of_element_located((By.NAME, "firstName"))).send_keys("Kushala")
driver.find_element(By.NAME, "lastName").send_keys("Shrestha")
driver.find_element(By.NAME, "email").send_keys(temp_email)
dynamic_phone = f"98{str(int(time.time()))[-8:]}"
driver.find_element(By.NAME, "phoneNumber").send_keys(dynamic_phone)
driver.find_element(By.NAME, "password").send_keys("Hello@1234")
driver.find_element(By.NAME, "confirmPassword").send_keys("Hello@1234")
driver.find_element(By.XPATH, "//button[text()='Next']").click()
print("🕒 Waiting for OTP email to arrive...")

# ==== 4. Switch back to temp mail tab ====
driver.switch_to.window(driver.window_handles[0])
otp_code = fetch_otp_from_tempmail(driver)

if not otp_code:
    print("OTP not received, exiting.")
    driver.quit()
    exit()

# ==== 5. Switch back to signup tab and verify OTP ====
driver.switch_to.window(driver.window_handles[1])
otp_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[data-input-otp='true']")))
otp_input.send_keys(otp_code)
driver.find_element(By.XPATH, "//button[text()='Verify Code']").click()
print("OTP Verified Successfully!")

# Continue rest of signup
wait_and_type(driver, By.NAME, "agency_name", "Vrit Technologies")
wait_and_type(driver, By.NAME, "role_in_agency", "Intern")
wait_and_type(driver, By.NAME, "agency_email", "vrittechnologies@example.com")
wait_and_type(driver, By.NAME, "agency_website", "www.vrittechnologies.com")
wait_and_type(driver, By.NAME, "agency_address", "Lalitpur, Nepal")

combobox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[role='combobox']")))
combobox.click()
search_input = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[placeholder='Search...']")))
search_input.send_keys("Nepal")
wait.until(EC.element_to_be_clickable((By.XPATH, "//div[normalize-space()='Nepal']"))).click()

next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and contains(., 'Next')]")))
driver.execute_script("arguments[0].click();", next_btn)

select_elem = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "select[aria-hidden='true']")))
experience_select = Select(select_elem)
random_value = str(random.randint(1, 10))
experience_select.select_by_value(random_value)

wait_and_type(driver, By.NAME, "number_of_students_recruited_annually", "1000")
wait_and_type(driver, By.NAME, "focus_area", "provide internship")
wait_and_type(driver, By.NAME, "success_metrics", "87")

check_box(driver, "Admission Applications")
check_box(driver, "Visa Processing")

wait_and_click(driver, By.XPATH, "//button[@type='submit' and text()='Next']")

wait_and_type(driver, By.NAME, "business_registration_number", "1276836")
combobox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[role='combobox']")))
combobox.click()
search_input = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[placeholder='Search...']")))
search_input.clear()
search_input.send_keys("Canada")
wait.until(EC.element_to_be_clickable((By.XPATH, "//div[normalize-space()='Canada']"))).click()

check_box(driver, "Universities")
check_box(driver, "Colleges")

driver.find_elements(By.CSS_SELECTOR, "input[type='file']")[0].send_keys(os.path.abspath("company-registration-certificate-nepal.jpeg"))
driver.find_elements(By.CSS_SELECTOR, "input[type='file']")[1].send_keys(os.path.abspath("educertificate.jpeg"))

wait_and_click(driver, By.XPATH, "//button[@type='submit' and text()='Submit']")
print("Signup flow completed successfully!")

WebDriverWait(driver, 30).until(EC.url_contains("/admin/profile"))
time.sleep(5)
driver.quit()