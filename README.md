# Signup Automation with Selenium & MailSlurp

This project automates the signup process on the [Authorized Partner App](https://authorized-partner.netlify.app/login) using **Python, Selenium, and MailSlurp API**.  
The entire signup flow is fully automated without manual intervention.

---

## Project Overview
- Automates signup flow.
- Integrates with **MailSlurp API** to fetch OTP automatically from a temporary inbox.

---

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/signup-automation-selenium.git
cd signup-automation-selenium
```

### 2. Create Virtual Environment (optional but recommended)
```bash
python -m venv .venv
```

Activate:
- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **Linux/Mac:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Script
Run the automation script:
```bash
python signup_automation.py
```

## Environment & Tools
- **Language:** Python 3.x  
- **Frameworks/Libraries:** Selenium, Requests, MailSlurp Client  
- **WebDriver:** ChromeDriver (version must match your Chrome browser)  
- **OS:** Works on Windows/Mac/Linux  

---

## Repository Structure
```
qa-task-signup-automation/
│── signup_automation.py      # Main Selenium automation script
│── requirements.txt          # Python dependencies
│── README.md                 # Documentation
│── Test Report.pdf           # Test report
│── demo_video.mp4            # Demo recording of script execution
```

---

## Test Report
See **test_report.docx** for detailed execution steps and results.  
Summary:
- Positive flow tested successfully (signup completed with OTP verification).

---

## Demo Video
The full automation process has been recorded in `demo_video.mp4`.

---

## Notes
- MailSlurp API key must be configured in the script:  
  ```python
  API_KEY = "your-mailslurp-api-key"
  ```
- OTP verification is fully automated using [MailSlurp](https://www.mailslurp.com/).

---

## Author
- Kushala Shrestha 

