from playwright.sync_api import expect, Page
from QA_Automation_playwright.utils.logger import get_logger
import os

file_name = os.path.splitext(os.path.basename(__file__))[0]

logger, get_dir = get_logger(test_name = file_name)


def test_mouse_hover(page: Page):

    page.goto("http://testautomationpractice.blogspot.com/")
    logger.info("browser opened successfully")

    button = page.locator(".dropbtn")
    logger.info("Mouse hover locator is located successfully")
    button.scroll_into_view_if_needed()
    button.hover()
    logger.info("mouse is hover successfully in the target locator")
    page.wait_for_timeout(4000)

    value = page.locator(".dropdown-content a")

    for i in range(2):
        values_is = value.nth(i).text_content()
        print("values is",values_is)

        if values_is.lower() == "LAPTOPS".lower():
            value.nth(i).hover()
            logger.info("Mouse is hover on values of the locator is 'Laptops'")
            print("hover successfully")

        else:
            print("not hover successfully")





