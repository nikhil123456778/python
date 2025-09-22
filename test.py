import time, pickle, os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import smtplib

PORTAL_URL = "https://portal.irishimmigration.ie"
EMAIL = "nikhilbholu083@gmail.com"
APP_PASSWORD = "lvbj fyka rnrl iqok"   # create from Google Account > Security > App Passwords
TO_EMAIL = "nikhilbholu083@gmail.com"


def send_email(msg):
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(EMAIL, APP_PASSWORD)
    message = f"Subject: Immigration Slot Available!\n\n{msg}"
    server.sendmail(EMAIL, TO_EMAIL, message)
    server.quit()

def save_cookies(driver, path="cookies.pkl"):
    with open(path, "wb") as file:
        pickle.dump(driver.get_cookies(), file)

def load_cookies(driver, path="cookies.pkl"):
    if os.path.exists(path):
        cookies = pickle.load(open(path, "rb"))
        for cookie in cookies:
            driver.add_cookie(cookie)

def login_and_save(driver):
    driver.get(PORTAL_URL)
    input("👉 Please log in manually and enter OTP, then press ENTER here...")
    save_cookies(driver)

def check_slots():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)

    driver.get(PORTAL_URL)
    time.sleep(2)

    # load saved cookies (skip login if available)
    if os.path.exists("cookies.pkl"):
        load_cookies(driver)
        driver.refresh()
        time.sleep(2)
    else:
        login_and_save(driver)

    # navigate to reschedule page
    try:
        # go to registration → reschedule → continue
        driver.find_element(By.LINK_TEXT, "Registration").click()
        driver.find_element(By.LINK_TEXT, "Reschedule Appointment").click()
        driver.find_element(By.XPATH, "//button[contains(text(),'Continue')]").click()
        time.sleep(3)
    except Exception as e:
        print("Navigation error:", e)
        driver.quit()
        return

    # scan calendar until December
    for _ in range(4):  # example: check 4 months ahead
        month_text = driver.find_element(By.CLASS_NAME, "calendar-month-header").text
        print(f"Checking {month_text}...")

        slots = driver.find_elements(By.CSS_SELECTOR, "td.clickable")  # adjust selector
        if slots:
            send_email(f"Slots found in {month_text}! Check the portal now.")
            print("[+] Slot found, email sent!")
            driver.quit()
            return

        # go to next month
        try:
            next_button = driver.find_element(By.XPATH, "//button[contains(text(),'>>')]")
            next_button.click()
            time.sleep(2)
        except:
            print("No more months.")
            break

    print("[-] No slots available.")
    driver.quit()

if __name__ == "__main__":
    while True:
        check_slots()
        time.sleep(300)  # check every 5 minutes
