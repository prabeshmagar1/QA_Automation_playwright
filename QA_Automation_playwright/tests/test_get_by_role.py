from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name = get_logger(file_name)

def test_get_by_role(page:Page):
    try:
        # open the page
        page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html#")
        logger.info("page is open successfully")

        heading = page.get_by_role("heading", name="Buttons")
        expect(heading).to_be_visible()
        logger.info("heading is opeon successfully")
        heading.scroll_into_view_if_needed()


        button = page.get_by_role("button", name="Primary Action")
        expect(button).to_be_enabled()

        button.click()
        expect(button).to_be_enabled()
        logger.info("button is clickable successfully")

        checkbox = page.get_by_role("checkbox", name="Accept terms")
        expect(checkbox).not_to_be_checked()
        checkbox.check()
        expect(checkbox).to_be_checked()
        logger.info("checkbox is checked successfully")

        alert = page.get_by_role("checkbox", name= "This is an important alert message!")
        expect(alert).to_be_visible()
        logger.info("checkbox is checked successfully")

        form = page.get_by_role("textbox", name="Username:", exact=False)
        expect(form).to_be_visible()
        form.fill("prabesh")
        logger.info("form is visible successfully")

        navigation = page.get_by_role("navigation", name= "Home")
        expect(navigation).to_be_visible()
        logger.info("navigation is visible successfully")
        page.wait_for_load_state("networkidle")


    except Exception as ex:
        logger.error(f'Failed Test {str(ex)}')
        screen_path = os.path.join(dir_name, f'{file_name}.png')
        page.screenshot(path=screen_path)

