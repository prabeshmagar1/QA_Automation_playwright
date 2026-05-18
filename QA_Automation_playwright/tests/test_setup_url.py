from logging import exception

from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

test_file = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name = get_logger(test_name=test_file)

def test_setup(page: Page):
     try:

         page.goto("https://testautomationpractice.blogspot.com/")
         logger.info("page is opened successfully")

         expect(page).to_have_url("https://testautomationpractice.blogspot.com/")
         logger.info("opened correct url successfully")
         page.wait_for_load_state("networkidle")
         page.wait_for_timeout(5)
         page.close()
         logger.info("browser is closed successfully")

     except Exception as e:
         logger.error(f"Test Failed!{str(e)}")
         screen_path = os.path.join(dir_name, f'{test_file}.png')
         page.screenshot(path=screen_path)
