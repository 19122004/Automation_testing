from time import sleep

from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import os
import time

ACCOUNT_EMAIL="z81412155@gmail.com"
ACCOUNT_PASSWORD="#diya2301"
LOGIN_URL="https://www.instagram.com/accounts/login/?hl=en"
SIMILAR_ACCOUNT="chefsteps"


class InstaFollower():
    def __init__(self):
        chrome_option = webdriver.ChromeOptions()
        chrome_option.add_experimental_option("detach", True)
        chrome_option.add_argument("--incognito")
        self.driver = webdriver.Chrome(options=chrome_option)
        self.driver.get(LOGIN_URL)
        self.wait = WebDriverWait(self.driver, 5)

    def login(self):
        #fill the login form
        email_input = self.wait.until(ec.presence_of_element_located((By.NAME, "username")))
        email_input.clear()
        email_input.send_keys(ACCOUNT_EMAIL)

        password_input = self.wait.until(ec.presence_of_element_located((By.NAME, "password")))
        password_input.clear()
        password_input.send_keys(ACCOUNT_PASSWORD)

        login_btn = self.driver.find_element(By.XPATH, '//*[@id="loginForm"]/div[1]/div[3]/button')
        login_btn.click()

        time.sleep(10)
        not_now= self.driver.find_element(By.CSS_SELECTOR, "div[role='button'][tabindex='0']")
        not_now.click()
        time.sleep(5)

    def find_followers(self):
        time.sleep(5)
        self.driver.get(f"https://www.instagram.com/{SIMILAR_ACCOUNT}/")

        followers_button = WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable((By.XPATH, "//a[contains(@href, '/followers')]")))

        followers_button.click()

        # Add longer sleep after clicking to allow modal to fully load
        time.sleep(5)


    def scroll_and_follow(self , scroll_rounds=10):
        wait = WebDriverWait(self.driver, 10)

        # Wait for modal
        wait.until(ec.presence_of_element_located((By.XPATH, "//div[@role='dialog']")))
        print("✅ Modal found")

        # Locate scrollable container (new selector)
        try:
            scroll_box =self.wait.until(ec.presence_of_element_located(
                (By.CSS_SELECTOR, "div.x1rife3k"))
            )
            print("✅ Scroll box found")
        except:
            print("❌ Scroll box not found")
            return

        for round in range(scroll_rounds):
            follow_buttons = self.driver.find_elements(By.CSS_SELECTOR, "button[class*='_asw']")
            print(f"🔁 Round {round+1}: Found {len(follow_buttons)} follow buttons")
            for btn in follow_buttons:
                try:
                    btn.click()
                    time.sleep(1)
                except:
                    continue

            self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scroll_box)
            time.sleep(2)

    print("✅ Scroll and follow complete")









bot = InstaFollower()
bot.login()
bot.find_followers()
bot.scroll_and_follow()
