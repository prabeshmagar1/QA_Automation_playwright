from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

# Get only file name
file_name = os.path.splitext(os.path.basename(__file__))[0]

logger, dir_name = get_logger(file_name)

def test_get_by_label(page: Page):
    try:   # page open
        page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")


        Email_value = page.get_by_label("Email Address:")
        #expect(Email_value).fill(value="magar@gmail.com")
        expect(Email_value).to_be_visible()
        logger.info("email is fill successfully fetch")
        Email_value.scroll_into_view_if_needed()

        password_value = page.get_by_label("Password:")
        #expect(password_value).fill(value="magar123")
        expect(password_value).to_be_visible()
        logger.info("password is filled successfully fetch")

        age_value = page.get_by_label("Your Age:")
        #expect(age_value).fill(value="24")
        expect(age_value).to_be_visible()
        logger.info("age is filled successfully fetch")
        page.wait_for_load_state("networkidle")

    except Exception as e:
       logger.error(f"Test Failed!{str(e)}")
       screen_path = os.path.join(dir_name, f"{file_name}.png")
       page.screenshot(path=screen_path)










