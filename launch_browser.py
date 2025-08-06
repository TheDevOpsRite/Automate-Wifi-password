# ⚠️ DISCLAIMER:
# This project is created **strictly for educational purposes** to demonstrate Python automation concepts using public tools like Selenium and OCR.  
# ❗Do not use this script on any network or device that you do not own or have explicit permission to access.

# The intent of this video is to help developers and cybersecurity learners understand the basics of browser automation, task scheduling, and secure credential handling.

# 👨‍💻 Use responsibly. The creator is not responsible for any misuse or violation of terms by viewers.

# 🛡️ Always secure your credentials and test only in controlled, authorized environments.


# Follow the readme to install the required libraries and set up the environment variables.

import os 
import time 
import random
import string
from datetime import datetime
from selenium import webdriver 
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
from PIL import Image
import pytesseract
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions as EC

#wait function
def waiting():
    time.sleep(2)
    
#email libs
import smtplib   # pre installed library 
from email.mime.text import MIMEText 
# server 
smtp_server = 'smtp.gmail.com'
port = 587 

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe" # Your tesseract location 

#loading the env varibales-----
load_dotenv()
username = os.getenv("ROUTER_USERNAME")
password = os.getenv("ROUTER_PASSWORD")
#---------------------------------------------------

# brave and chrome driver setup
brave_path = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe" # Your brave/other browser path 
chrome_driver_path = r"Z:\automate_password\chromedriver.exe"  # path to your chrome driver executable
#--------------------------------------------------------

chrome_options = Options()
chrome_options.binary_location = brave_path
# chrome_options.add_argument("--headless") # Uncomment this line to run in headless mode
chrome_options.add_argument("--disable-gpu")

Service = Service(chrome_driver_path)
driver = webdriver.Chrome(service=Service , options=chrome_options)

# opening router login page
driver.get("http://192.168.1.200/admin/login.asp") # Your router login page URL
time.sleep(2)

#capture the captcha content 
captcha_element = driver.find_element(By.XPATH, '//*[@id="check_code"]')       # make sure your xpath is correct 
captcha_element.screenshot("captcha.png")

#OCR on captcha
captcha_text = pytesseract.image_to_string(Image.open("captcha.png") , config='--psm 7').strip()
print("Detected Captcha : " , captcha_text)

# login to the UI
driver.find_element(By.XPATH , '//*[@id="username1"]').send_keys(username)   # remeber XPAths should be correct 
driver.find_element(By.XPATH , '//*[@id="psd1"]').send_keys(password)
driver.find_element(By.XPATH , '//*[@id="verification_code"]').send_keys(captcha_text)
driver.find_element(By.XPATH, '//*[@id="contact"]/div[5]/input[1]').click()
time.sleep(3)

# generate pAssword 
new_password = "Auto" + ''.join(random.choices(string.ascii_lowercase + string.digits , k=8)) # Auto prefix with 8 random characters
print("New Wi-fi Password " , new_password)

#switch to login page 
driver.get("http://192.168.1.200/wlwpa.asp")      # Your router Wi-Fi settings page URL
time.sleep(2)

#detecting the actual frame 
frames = driver.find_elements(By.TAG_NAME, "frame")
iframes = driver.find_elements(By.TAG_NAME, "iframe")
print(f"Frames found : {len(frames)}")
print(f"Iframes found : {len(iframes)}")

# switch into the frame 
#WebDriverWait(driver , 10).until(EC.frame_to_be_available_and_switch_to_it(By.TAG_NAME, "frame"))
#WebDriverWait(driver , 2).until(EC.frame_to_be_available_and_switch_to_it((By.TAG_NAME, "frame")))

waiting()

# navigate to WLAN SECURITY 
psw_input = driver.find_element(By.XPATH , '//*[@id="wpapsk"]')
psw_input.clear()
psw_input.send_keys(new_password)

waiting()
#click the apply button 
driver.find_element(By.XPATH , '/html/body/blockquote/form/input[3]').click()  # apply button Xpath/full path
time.sleep(2)
print("Password Updated and applied\n")

#email setup
sender_email = 'Your_sender_email_for_verification' # Your email address
reciver_email = 'reciever_email_to_recieve_chaged_password' # Email address to send the new password
message = f"Hello YourName!\n This is an automated email from your Wi-Fi Script\n The script applied new password to your connection \n you can authenticate wi-fi to connect to your device using the password {new_password}"
# creating mime text for content
msg = MIMEText(message)
msg['subject'] = 'Email using smtp'
msg['from'] = sender_email
msg['to'] = reciver_email

# setting up the connection 
with smtplib.SMTP(smtp_server , port) as server:
    server.starttls()
    
    #login password 
    password = "Your_app_password" # go to your email then Manage google account and create an app password for this script in the security tab
    server.login(sender_email , password)
    
    #send email
    server.sendmail(sender_email , reciver_email , msg.as_string())
    print("password has been sent to the provided email successfully.\n")


with open("wifi_password_log.txt" , "a") as log_file:
    log_file.write(f"{datetime.now()}:{new_password}\n")
    

driver.quit()    
