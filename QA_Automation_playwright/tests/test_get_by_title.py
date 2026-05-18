from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os
file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name = get_logger(file_name)

def test_get_by_title(page: Page):
    try:

        page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html#")
        logger.info("page is redirect successfully")

        value = page.get_by_title("HyperText Markup Language")
        expect(value).to_be_visible()
        logger.info("title is visived successfully")
        value.scroll_into_view_if_needed()

        values = page.get_by_title("Home page link")
        expect(values).to_be_visible()
        logger.info("title is visited successfully")
        page.wait_for_load_state("networkidle")
        value.scroll_into_view_if_needed()
        page.wait_for_timeout(5000)


    except Exception as ex:
        logger.error(f'Failed test{str(ex)}')
        screen_path = os.path.join(dir_name, f'{file_name}.png')
        page.screenshot(path= screen_path)
