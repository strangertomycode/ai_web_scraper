import selenium.webdriver as webdriver
from selenium.webdriver.chrome.service import Service


def scrape_website(website):
    print("Launching your browser")

    # chrome_driver_path = "./chromedriver"
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service=Service(), options=options)

    try:
        driver.get(website)
        print("Page loaded...")
        html = driver.page_source

        return html

    finally:
        driver.quit()
