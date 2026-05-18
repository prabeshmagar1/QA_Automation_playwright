from playwright.sync_api import expect, Page
from QA_Automation_playwright.utils.logger import get_logger
import os

file_path = os.path.splitext(os.path.basename(__file__))[0]

logger, dir_name = get_logger(test_name=file_path)

def test_multiple_dropdown(page:Page):
    try:
        page.goto("https://testautomationpractice.blogspot.com/")
        logger.info("page is open successfully")

        # USING THE LABEL TO GET HE MULTIPLE DROPDOWN SELECTION
        page.locator("#colors").select_option(['Red','Green','White'])
        logger.info("page is open successfully")




    except Exception as e:
        logger.error(f'Failed test{str(e)}')
        path = os.path.join(dir_name, f'{file_path}.png')
        page.screenshot(path=path)