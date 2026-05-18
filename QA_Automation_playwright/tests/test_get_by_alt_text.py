from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

# Get only file name
file_name = os.path.splitext(os.path.basename(__file__))[0]

logger, dir_name = get_logger(file_name)

def test_get_by_alt_text(page: Page):

  try:
     page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
     logger.info("page is opened successfully")

     value = page.get_by_alt_text("logo image")
     value.scroll_into_view_if_needed()
     expect(value).to_be_visible()
     page.wait_for_timeout(2000)
     #page.wait_for_load_state("load")
     logger.info("page image is visiable successfully")
     #page.close()
     logger.info("page is closed successfully")

  except Exception as ex:
     logger.error(f"Test failed!{str(ex)}")
     screenshot_path = os.path.join(dir_name, f"{file_name}.png")
     page.screenshot(path=screenshot_path)


