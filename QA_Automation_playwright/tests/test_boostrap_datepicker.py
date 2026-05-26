from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os


file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, get_dir = get_logger(test_name= file_name)

def test_bootstrap_datepiker(page: Page):

    page.goto("https://testautomationpractice.blogspot.com/")
    logger.info("Browser is opened successfully")

    expect(page).to_have_url("https://testautomationpractice.blogspot.com/")
    logger.info("Validation is working successfully")

    # EXPECTED DATE FOR THE DATE PICKER
    target_year = "2028"
    target_month = "december".lower()
    target_day = "1"


    # CALLING THE MAIN FUNCTION
    boostrap_datepicker(page,target_year=target_year, target_month=target_month, target_day=target_day)
    logger.info("Function is called successfully")



def boostrap_datepicker(page: Page, target_year,target_month,target_day):
 try:

        page.wait_for_timeout(5000)
        start_date = page.locator("#start-date")
        start_date.scroll_into_view_if_needed()
        start_date.click()
        expect(start_date).to_be_visible()
        values  = start_date.input_value()
        print("Start date is", values)


 except Exception as e:
     raise

