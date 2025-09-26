import re, time, requests, os, random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

API_KEY = "cbcb99c1df3191093eb2ccfe9f54de93aa81dd9a04d25f4ad95ae408f33ea437"
MAILSLURP_URL = "https://api.mailslurp.com"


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


def check_box(label):
    el = driver.find_element(By.XPATH, f"//label[contains(text(),'{label}')]/..//button[@role='checkbox']")
    if el.get_attribute("aria-checked") == "false":
        el.click()
        

# ==== 1. Create MailSlurp inbox ====
inbox = requests.post(
    f"{MAILSLURP_URL}/inboxes",
    headers={"x-api-key": API_KEY}
).json()
print("Created inbox:", inbox)
email_address = inbox["emailAddress"]
inbox_id = inbox["id"]

# ==== 2. Launch Browser ====
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://authorized-partner.netlify.app/login")

wait = WebDriverWait(driver, 20)

# ==== 3. Navigate to Sign Up ====
driver.find_element(By.LINK_TEXT, "Sign Up").click()
time.sleep(1)
agree_checkbox = wait.until(EC.element_to_be_clickable((By.ID, "remember")))
agree_checkbox.click()
driver.find_element(By.XPATH, "//button[text()='Continue']").click()

# ==== 4. Fill Signup Form ====
wait.until(EC.presence_of_element_located((By.NAME, "firstName"))).send_keys("Kushala")
time.sleep(1)
driver.find_element(By.NAME, "lastName").send_keys("Shrestha")
time.sleep(1)
driver.find_element(By.NAME, "email").send_keys(email_address)
time.sleep(1)
dynamic_phone = f"98{str(int(time.time()))[-8:]}"
driver.find_element(By.NAME, "phoneNumber").send_keys(dynamic_phone)
time.sleep(1)
driver.find_element(By.NAME, "password").send_keys("Hello@1234")
time.sleep(1)
driver.find_element(By.NAME, "confirmPassword").send_keys("Hello@1234")

driver.find_element(By.XPATH, "//button[text()='Next']").click()

# ==== 5. Wait for OTP Email ====
otp_code = None
for _ in range(20):
    mails = requests.get(
        f"{MAILSLURP_URL}/inboxes/{inbox_id}/emails",
        headers={"x-api-key": API_KEY}
    ).json()

    if mails:
        email_id = mails[0]["id"]
        email_data = requests.get(
            f"{MAILSLURP_URL}/emails/{email_id}",
            headers={"x-api-key": API_KEY}
        ).json()
        email_body = email_data.get("body", "") or email_data.get("bodyExcerpt", "")

        match = re.search(r">\s*(\d{6})\s*<", email_body) or re.search(r"\b\d{6}\b", email_body)

        if match:
            otp_code = match.group(1) if match.lastindex else match.group(0)
            print("OTP received:", otp_code)
            break

    time.sleep(3)

if not otp_code:
    print("OTP not received")
    driver.quit()
    exit()

otp_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[data-input-otp='true']")))
otp_input.send_keys(otp_code)
driver.find_element(By.XPATH, "//button[text()='Verify Code']").click()
print(" OTP Verified")

wait_and_type(driver, By.NAME, "agency_name", "Vrit Technologies")
wait_and_type(driver, By.NAME, "role_in_agency", "Intern")
wait_and_type(driver, By.NAME, "agency_email", "vrittechnologies@example.com")
wait_and_type(driver, By.NAME, "agency_website", "www.vrittechnologies.com")
wait_and_type(driver, By.NAME, "agency_address", "lalitpur, Nepal")

# Region selection
wait = WebDriverWait(driver, 10)
combobox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[role='combobox']")))
combobox.click()
search_input = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[placeholder='Search...']")))
search_input.clear()
search_input.send_keys("Nepal")
nepal_option = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//div[normalize-space()='Nepal']"))
)
nepal_option.click()

next_btn = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and contains(., 'Next')]"))
)
try:
    next_btn.click()
except:
    driver.execute_script("arguments[0].click();", next_btn)

# === Professional Experience ===
wait = WebDriverWait(driver, 10)
select_elem = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "select[aria-hidden='true']"))
)
experience_select = Select(select_elem)
random_value = str(random.randint(1, 10))
experience_select.select_by_value(random_value)
driver.execute_script(
    "arguments[0].dispatchEvent(new Event('change', {bubbles:true}))", select_elem
)
print("Selected experience:", random_value)
wait_and_type(driver, By.NAME, "number_of_students_recruited_annually", "1000")
wait_and_type(driver, By.NAME, "focus_area", "provide internship")
wait_and_type(driver, By.NAME, "success_metrics", "87")

check_box("Admission Applications")
check_box("Visa Processing")

wait_and_click(driver, By.XPATH, "//button[@type='submit' and text()='Next']")

# === Business & Documents ===
wait_and_type(driver, By.NAME, "business_registration_number", "1276836")
combobox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[role='combobox']")))
combobox.click()
search_input = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[placeholder='Search...']")))
search_input.clear()
search_input.send_keys("Canada")
canada_option = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//div[normalize-space()='Canada']"))
)
canada_option.click()

check_box("Universities")
check_box("Colleges")
driver.find_elements(By.CSS_SELECTOR, "input[type='file']")[0].send_keys(os.path.abspath("company-registration-certificate-nepal.jpeg"))
driver.find_elements(By.CSS_SELECTOR, "input[type='file']")[1].send_keys(os.path.abspath("educertificate.jpeg"))

wait_and_click(driver, By.XPATH, "//button[@type='submit' and text()='Submit']")

print("Signup flow completed successfully!")
WebDriverWait(driver, 30).until(
    EC.url_contains("/admin/profile")
)
time.sleep(5)
driver.quit()