from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

file_name  = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name = get_logger(test_name = file_name)

def test_tag_class_css(page: Page):
    try:
        # open the url
        page.goto("https://demowebshop.tricentis.com/")
        logger.info("Url is open successfully")

        value =  page.locator("input.search-box-text")
        logger.info("tag and class locator is working successfully")

        expect(value).to_be_visible()
        page.wait_for_selector(".search-box-text")
        logger.info("tag and class locator is working successfully")

    except Exception as e:
        logger.error(f'Failed Test{str(e)}')
        screen_path = os.path.join(dir_name,f'{file_name}.png')
        page.screenshot(path=screen_path)
        logger.warning(f'Failed Test{str(e)}')
