from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os
import time

file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name = get_logger(test_name=file_name)

def test_tag_id_css(page: Page):
    try:
        page.goto("https://demowebshop.tricentis.com/")
        logger.info("Page URL is open successfully")


        value = page.locator("input#small-searchterms")
        logger.info("locator is locating the correct tag and id")
        search_term = "T-shirts".lower()
        value.fill(search_term)
        logger.info("value is filled in the search bar")
        time.sleep(1)

        value1  = page.locator("input.button-1.search-box-button")
        value1.click()
        expect(page).to_have_url("https://demowebshop.tricentis.com/search?q=t-shirts")
        logger.info("the search button is opened successfully")
        #page.wait_for_load_state("networkidle")
        time.sleep(1)

        value2 = page.locator("input#As")
        expect(value2).to_be_visible()
        expect(value2).to_be_enabled()
        logger.info("checkbox in enable state ")
        value2.check()
        expect(value2).to_be_checked()
        logger.info("checkbox is checked successfully")
        time.sleep(1)

        value3 = page.get_by_label("Category:")
        expect(value3).to_be_enabled()
        logger.info("After checkbox is checked values are shown")
        expect(value3).to_be_visible()
        logger.info("Page locator tag and id is visible successfully")
        time.sleep(2)


        value4 = page.locator("input#Isc")
        expect(value4).to_be_visible()
        expect(value4).to_be_enabled()
        logger.info("checkbox in enabled state")
        value4.check()
        expect(value4).to_be_checked()
        logger.info("checkbox is enabled")
        time.sleep(2)


        value5 = page.locator("input.button-1.search-button[type='submit']")
        expect(value5).to_be_visible()
        expect(value5).to_be_enabled()
        value5.click()
        logger.info("search button is clicekd successfully")
        expect(page).to_have_url("https://demowebshop.tricentis.com/search?Q=t-shirts&As=true&As=false&Cid=0&Isc=true&Isc=false&Mid=0&Pf=&Pt=&Sid=false")
        logger.info(" Url is opended successfully")
        page.wait_for_load_state("networkidle")
        time.sleep(2)



    except Exception as e:
        logger.error(f'Failed Test{str(e)}')
        screen_path = os.path.join(dir_name,f'{file_name}.png')
        page.screenshot(path=screen_path)
        logger.warning(f'Failed Test{str(e)}')