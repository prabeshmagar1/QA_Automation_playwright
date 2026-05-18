from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name = get_logger(test_name= file_name)


def test_get_by_text(page: Page):
    try:
        # open the page 
        page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
        logger.info("Url is open successfully")

        value = page.get_by_text("Another paragraph with colored text for demonstration.")
        logger.info("Get the text 'get_by_test'")
        value.scroll_into_view_if_needed()
        expect(value).to_be_visible()
        logger.info("text is visible successfully")
        page.wait_for_load_state("networkidle")
        #page.wait_for_timeout(150000)

    except Exception as e:
        logger.error(f'failed test{str(e)}')
        screenshot_path = os.path.join(dir_name, f'{file_name}.png')
        page.screenshot(path= screenshot_path)






