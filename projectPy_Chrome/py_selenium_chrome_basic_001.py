import time
from selenium import webdriver
import pandas as pd

website = "https://ollama.com/rafw007"
path = r"C:\Users\hotkt\Documents\GitHub\python_dev\projectPy_Chrome\chromedriver-win64\chromedriver.exe"

from selenium.webdriver.chrome.service import Service

# Create a Service object with the chromedriver path
service = Service(path)

# Create driver without passing path (Selenium handles Chrome automatically)
driver = webdriver.Chrome(service=service)
driver.get(website)

# Verify the page loaded correctly
print(f"Page title: {driver.title}")  

# Find all <span> elements with specific CSS class (group-hover, underline, truncate)
# Using XPath to filter by class attribute
spans = driver.find_elements('xpath', '//span[contains(@class, "group-hover") and contains(@class, "underline") and contains(@class, "truncate")]')

for span in spans:
    print(span.text)  

# Optional: Take a screenshot to verify
# driver.save_screenshot("screenshot.png")

# Wait 5 seconds before closing
time.sleep(5)

# Close the browser
driver.quit()