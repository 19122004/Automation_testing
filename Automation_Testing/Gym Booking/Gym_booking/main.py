from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import os
import time

ACCOUNT_EMAIL="student@test.com"
ACCOUNT_PASSWORD="password123"
GYM_URL="https://appbrewery.github.io/gym/"

chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach", True)
# disable chrome password manager
chrome_option.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
})
# This ensures no saved sessions, cookies, or credentials are loaded.
chrome_option.add_argument("--incognito")
driver = webdriver.Chrome(options=chrome_option)

# create a folder for the chrome profile selenium will use every time
user_data_dir = os.path.join(os.getcwd(),"chrome_profile")

# include double -- for command line arguments to Chrome
chrome_option.add_argument(f"--user-data-dir={user_data_dir}")

# navigate to site
driver.get(GYM_URL)

#--------Automated login----------

wait = WebDriverWait(driver, 2)

#click login button to go to login page
login_btn = wait.until(ec.presence_of_element_located((By.ID, "login-button")))
login_btn.click()

#fill the login form
email_input = wait.until(ec.presence_of_element_located((By.ID, "email-input")))
email_input.clear()
email_input.send_keys(ACCOUNT_EMAIL)

password_input = wait.until(ec.presence_of_element_located((By.ID, "password-input")))
password_input.clear()
password_input.send_keys(ACCOUNT_PASSWORD)

# Click Login
submit_btn = driver.find_element(By.ID, "submit-button")
submit_btn.click()

# Wait for schedule page to load
# class booking: book upcoming tuesday class
wait.until(ec.presence_of_element_located((By.ID, "schedule-page")))
class_cards = driver.find_elements(By.CSS_SELECTOR, "div[id^='class-card-']")

# -----------book every tuesday thursday class at 6pm----------
#--------add counters for your scripts to provide a summary-------------

booked_count = 0
waitlist_count = 0
already_booked_count = 0
processed_classes = []
for card in class_cards:
    day_group = card.find_element(By.XPATH, "./ancestor::div[contains(@id, 'day-group-')]")
    day_title = day_group.find_element(By.TAG_NAME, "h2").text

    if "Tue" in day_title or "Thu" in day_title:
        time_text = card.find_element(By.CSS_SELECTOR, "p[id^='class-time-']").text
        if "6:00 PM" in time_text:
            class_name = card.find_element(By.CSS_SELECTOR, "h3[id^='class-name-']").text
            button = card.find_element(By.CSS_SELECTOR, "button[id^='book-button-']")
            class_info = f"{class_name} on {day_title}"

            if button.text == "Booked":
                print(f"✓ Already booked: {class_info}")
                already_booked_count += 1
                processed_classes.append(f"[Booked] {class_info}")
            elif button.text == "Waitlisted":
                print(f"✓ Already on waitlist: {class_info}")
                already_booked_count += 1
                processed_classes.append(f"[Waitlisted] {class_info}")
            elif button.text == "Book Class":
                button.click()
                print(f"✓ Successfully booked: {class_info}")
                booked_count += 1
                processed_classes.append(f"[New Booking] {class_info}")
                time.sleep(2)
            elif button.text == "Join Waitlist":
                button.click()
                print(f"✓ Joined waitlist for: {class_info}")
                waitlist_count += 1
                processed_classes.append(f"[New Waitlist] {class_info}")
                time.sleep(2)

# print report summary
#
# print("\n--- BOOKING SUMMARY ---")
# print(f"Classes booked: {booked_count}")
# print(f"Waitlists joined: {waitlist_count}")
# print(f"Already booked/waitlisted: {already_booked_count}")
# print(f"Total Tuesday 6pm classes processed: {booked_count + waitlist_count + already_booked_count}")
#
# # Print detailed class list
# print("\n--- DETAILED CLASS LIST ---")
# for class_detail in processed_classes:
#     print(f"  • {class_detail}")

total_booked = already_booked_count+booked_count+waitlist_count
print(f"\n--- Total Tuesday/Thursday 6pm classes booked: {total_booked} ---")
print("\n--- VERIFYING ON MY BOOKINGS PAGE ---")

time.sleep(5)
my_bookings_link = wait.until(ec.element_to_be_clickable((By.ID, "my-bookings-link")))
my_bookings_link.click()

wait.until(ec.presence_of_element_located((By.ID, "my-bookings-page")))
time.sleep(5)
wait.until(ec.presence_of_all_elements_located((By.CSS_SELECTOR, "div[id*='card-']")))

verified_count = 0
all_cards = driver.find_elements(By.CSS_SELECTOR, "div[id*='card-']")

for card in all_cards:
    try:
        when_paragraph = card.find_element(By.XPATH, ".//p[strong[text()='When:']]")
        when_text = when_paragraph.text.strip()
        if ("Tue" in when_text or "Thu" in when_text) and "6:00 PM" in when_text:
            class_name = card.find_element(By.TAG_NAME, "h3").text
            print(f"  ✓ Verified: {class_name}")
            verified_count += 1
    except NoSuchElementException:
        continue

print(f"\n--- VERIFICATION RESULT ---")
print(f"Expected: {total_booked} bookings")
print(f"Found: {verified_count} bookings")
diff = verified_count - total_booked
if diff == 0:
    print("✅ SUCCESS: Exactly 2 classes verified (Tue & Thu).")
elif diff > 0:
    print(f"⚠️ Found {diff} extra booking(s) already present on account.")
else:
    print(f"❌ Missing {-diff} booking(s). Please re-run or refresh page.")



# def retry(func, retries=7, description=None):
#     for i in range(retries):
#         print(f"Trying {description}. Attempt: {i + 1}")
#         try:
#             return func()
#         except TimeoutError:
#             if i == retries - 1:
#                 raise
#             time.sleep(1)
# def login():
#     login_btn = wait.until(ec.element_to_be_clickable((By.ID, "login-button")))
#     login_btn.click()
#
#     email_input = wait.until(ec.presence_of_element_located((By.ID, "email-input")))
#     email_input.clear()
#     email_input.send_keys(ACCOUNT_EMAIL)
#
#     password_input = driver.find_element(By.ID, "password-input")
#     password_input.clear()
#     password_input.send_keys(ACCOUNT_PASSWORD)
#
#     submit_btn = driver.find_element(By.ID, "submit-button")
#     submit_btn.click()
#
#     wait.until(ec.presence_of_element_located((By.ID, "schedule-page")))
#
# # Here's how you would use them together
# retry(login, description="login")