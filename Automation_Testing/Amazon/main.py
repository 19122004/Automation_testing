from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.amazon.in/")
search_box = driver.find_element(By.ID, "twotabsearchtextbox")
search_box.send_keys("smartwatch", Keys.ENTER)

deal = driver.find_element(By.ID, value="filter-p_n_deal_type")
deal.click()


wait = WebDriverWait(driver, 15)

# Desired slider values (adjust as needed)
LOWER_POSITION = 30
UPPER_POSITION = 60

# Slider selectors (update if needed)
LOWER_SLIDER_SELECTORS = [
    (By.ID, "p_36/range-slider_slider-item_lower-bound-slider"),
    (By.CSS_SELECTOR, "[id*='lower-bound-slider']"),
    (By.XPATH, "//input[contains(@class, 'range-slider') and contains(@id, 'lower')]")
]
UPPER_SLIDER_SELECTORS = [
    (By.ID, "p_36/range-slider_slider-item_upper-bound-slider"),
    (By.CSS_SELECTOR, "[id*='upper-bound-slider']"),
    (By.XPATH, "//input[contains(@class, 'range-slider') and contains(@id, 'upper')]")
]

def find_element_with_fallback(selectors, wait_time=10):
    for by, selector in selectors:
        try:
            element = WebDriverWait(driver, wait_time).until(EC.presence_of_element_located((by, selector)))
            print(f"Found element using selector: {selector}")
            return element
        except TimeoutException:
            continue
    raise NoSuchElementException(f"Could not find element with any of the provided selectors: {selectors}")

def set_range_sliders():
    try:
        print("Locating sliders...")
        lower_slider = find_element_with_fallback(LOWER_SLIDER_SELECTORS)
        upper_slider = find_element_with_fallback(UPPER_SLIDER_SELECTORS)

        # Scroll sliders into view
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", lower_slider)
        time.sleep(0.5)

        # Optional: small drag to unlock slider if sticky
        actions = ActionChains(driver)
        actions.click_and_hold(lower_slider).move_by_offset(10, 0).release().perform()
        time.sleep(0.5)

        print(f"Setting lower slider to {LOWER_POSITION} and upper slider to {UPPER_POSITION}...")

        # Set slider values and dispatch input/change events to trigger UI update
        for _ in range(10):
            driver.execute_script(
                "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', {bubbles:true})); arguments[0].dispatchEvent(new Event('change', {bubbles:true}));",
                lower_slider, LOWER_POSITION)
            driver.execute_script(
                "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', {bubbles:true})); arguments[0].dispatchEvent(new Event('change', {bubbles:true}));",
                upper_slider, UPPER_POSITION)
            time.sleep(0.02)

        print("Sliders set. Note: You must manually click 'Go' or submit the form to apply filters.")
        return True

    except Exception as e:
        print(f"Error setting sliders: {e}")
        return False

# Run the slider setting function
set_range_sliders()

go_button = driver.find_element(By.CSS_SELECTOR, "span.a-button-inner > input[type='submit']")
go_button.click()

try:

    brand_checkbox = wait.until(EC.element_to_be_clickable((
        By.XPATH, '//*[@id="p_123/42717"]/span/a/div'

    )))
    brand_checkbox.click()
    print("Successfully clicked the 'noice' brand filter checkbox.")

except Exception as e:
    print("Failed to click the 'Boat' brand filter. The element might be hidden or the page structure has changed.")












