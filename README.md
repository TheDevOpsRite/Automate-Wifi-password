# Note:
This video is for education purpose only, Please note that Wifi policies does not allow such automations , Implementing automations is against the provider's policies. 



# Auto Change Wi-Fi Password🔐

This project is a Python-based automation tool that logs into a router's admin panel and changes the Wi-Fi password automatically. It's ideal for improving network security by frequently rotating the Wi-Fi password using browser automation, OCR, and Windows Task Scheduler.

## 🚀 Features
- Logs into the router web interface using Selenium
- Solves CAPTCHA using Tesseract OCR
- Generates a strong random Wi-Fi password
- Updates the router's WLAN password settings
- Logs the new password in a local text file
- Can be scheduled to run automatically every 2 days using Windows Task Scheduler

## 🧰 Tech Stack
- **Python 3.10+**
- **Selenium** (Web browser automation)
- **pytesseract** (OCR engine)
- **dotenv** (Securely store credentials)
- **Pillow** (Image handling)
- **Tesseract-OCR** (Installed separately)

## 📁 File Structure
```
automate_password/
│
├── launch_browser.py         # Main automation script
├── .env                      # Stores router credentials (not shared)
├── chromedriver.exe          # ChromeDriver for browser automation (version must be        matching with the browser)
├── captcha.png               # Captured CAPTCHA image (temp)
├── wifi_password_log.txt     # Log file with generated passwords
└── README.md                 # Project documentation
```

## ⚙️ Environment Setup

1. **Install dependencies**
```bash
pip install selenium python-dotenv pytesseract pillow
```

2. **Install Tesseract OCR**
- Download and install from: https://github.com/tesseract-ocr/tesseract
- Update the path in your Python script:
```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```
- install chromedriver binary executable from google that is compatible with your browser's version. Remember to use official website to download such binaries

3. **Setup `.env` file**
```
ROUTER_USERNAME=your_admin_username
ROUTER_PASSWORD=your_admin_password
```

## 🛡️ How It Works

1. Launches the router login page via Brave (headless)
2. Takes a screenshot of CAPTCHA and extracts text via OCR
3. Logs in using credentials and extracted CAPTCHA
4. Navigates to WLAN security page
5. Fills in a new auto-generated password
6. Applies changes and logs the new password locally

## 🕓 Automation with Windows Task Scheduler

- Open **Task Scheduler**
- Create a new task that runs `python z:\automate_password\launch_browser.py`
- Set the trigger to "Daily" or "Every 2 Days"

## 📓 Sample Output
```
Detected Captcha :  em88b
New Wi-fi Password : Autoxyz1234
Password Updated and applied
```

## 📎 Notes
- Works only with routers that allow local admin UI access (tested on http://192.168.1.200)
- Ensure the admin page and structure haven’t changed and the WebUI does not use strict javascript

## 🔒 Security Note
Store `.env` securely and do not expose it publicly.

---
⚠️ DISCLAIMER:
This project is created **strictly for educational purposes** to demonstrate Python automation concepts using public tools like Selenium and OCR.  
❗Do not use this script on any network or device that you do not own or have explicit permission to access.

The intent of this video is to help developers and cybersecurity learners understand the basics of browser automation, task scheduling, and secure credential handling.

👨‍💻 Use responsibly. The creator is not responsible for any misuse or violation of terms by viewers.

🛡️ Always secure your credentials and test only in controlled, authorized environments.
