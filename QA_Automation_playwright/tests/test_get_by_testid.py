from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name = get_logger(file_name)

def test_get_by_testid(page: Page):
    try:
        # open the page
        page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html#")
        logger.info("page is redicted successfully")

        profile_name = page.get_by_test_id("profile-name")
        expect(profile_name).to_be_visible()
        logger.info("page is open successfully")

        Edit_profile = page.get_by_test_id("edit-profile-btn")
        expect(Edit_profile).to_be_visible()
        logger.info("page is open successfully")
        Edit_profile.scroll_into_view_if_needed()
        page.wait_for_load_state("networkidle")


    except Exception as ex:
        logger.error(f'Failed Test {str(ex)}')
        screen_path = os.path.join(dir_name, f'{file_name}.png')
        page.screenshot(path=screen_path)