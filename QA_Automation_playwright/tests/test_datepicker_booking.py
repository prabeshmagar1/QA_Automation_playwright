from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

file_name  = os.path.splitext(os.path.basename(__file__))[0]

cwd = os.getcwd()

print("current",cwd)
print(file_name)

logger, dir_name = get_logger(test_name = file_name)

def test_datepicker_booking(page:Page):


    page.goto("https://www.booking.com/index.en-gb.html?aid=304142&label=gen173nr-10CAEoggI46AdIM1gEaKsBiAEBmAEzuAEXyAEM2AED6AEB-AEBiAIBqAIBuALU4LDQBsACAdICJGU5MzBiNTU1LWIxY2ItNDYzNS04ZTFhLWYwNDFkODEzODc2ZdgCAeACAQ")
    # logger.info("Booking.com browser is opened successfully")

    expect(page).to_have_url("https://www.booking.com/index.en-gb.html?aid=304142&label=gen173nr-10CAEoggI46AdIM1gEaKsBiAEBmAEzuAEXyAEM2AED6AEB-AEBiAIBqAIBuALU4LDQBsACAdICJGU5MzBiNTU1LWIxY2ItNDYzNS04ZTFhLWYwNDFkODEzODc2ZdgCAeACAQ")
    # logger.info("expected and actual applications opened successfully")


    booking_start_year = "2026"
    booking_start_month = "june".upper()
    booking_start_day = "10"

    booking_end_year = "2028"
    booking_end_month = "december".upper()
    booking_end_day = "25"

    page.locator(".de576f5064")
    logger.info("date picker option is opened successfully")

    start_date_picker(page, booking_start_year, booking_start_month, booking_start_day)
    logger.info("Start date picker function is calling")

    end_date_picker(page, booking_end_year, booking_end_month, booking_end_day)
    logger.info("End date picker function is calling")


# def start_date_picker(page:Page, year:str, month:str, day:str):
#     break_loop = False
#     while True:
#
#         current_month = page.locator
