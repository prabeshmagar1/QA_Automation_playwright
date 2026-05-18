import os
from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger

file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name = get_logger(test_name=file_name)

def test_logo_verify(page: Page):
    try:
        # first open the url
        page.goto("https://demowebshop.tricentis.com/")
        logger.info("Url is open successfully")

        logo = page.locator("img[src='/Themes/DefaultClean/Content/images/logo.png']")
        expect(logo).to_be_visible()

        logger.info("Logo is visible successfully")
        page.wait_for_timeout(timeout=6000)

    except Exception as e:
        logger.error(f'Failed Test{str(e)}')
        screen_path = os.path.join(dir_name,f'{file_name}.png')
        page.screenshot(path=screen_path)