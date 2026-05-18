from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger

import os
file_name = os.path.splitext(os.path.basename(__file__))[0]

logger, dir_name = get_logger(test_name= file_name)

def test_datepicker(page:Page):
    try:
        page.goto("https://testautomationpractice.blogspot.com/")
        logger.info("Browser and expect page is opened successfully")

        page_value = page.locator("#datepicker")
        logger.info("Date picker locator is located successfully")
        page_value.scroll_into_view_if_needed()
        page_value.click()
        logger.info("Date picker is clicked and opened successfully")

        # APPROACH 1
        # page_value.fill("2,12,2026")
        # print(page_value.inner_text())
        # page.wait_for_selector("#datepicker")
        # page.wait_for_timeout(2000)
        # expect(page_value).to_have_value("2,12,2026")

        is_future = True
        target_year = "2027"
        target_month = "June".lower()
        target_day = "10"

        date_picker(page,target_year,target_month,target_day, is_future)
        logger.info("Date manipulation function is executed successfully")
        # expect(page_value).is_have_value(target_year, target_month, target_day)
        logger.info("Expected date is selected successfully")


    except Exception as e:
        logger.error(f"Failed test {str(e)}")
        raise


def date_picker(page:Page,target_year,target_month,target_day,is_future):
        break_loop = False
        while not break_loop:
            current_month = page.locator(".ui-datepicker-month").text_content().lower()
            logger.info("Current month of calender is located successfully")
            print(f"Current month of calender {current_month} is located successfully")
            print(type(current_month))
            print(f"Current month {current_month} is located successfully")
            current_year = page.locator(".ui-datepicker-year").text_content()
            print(f"Current year of calender {current_year} is located successfully")
            print(type(current_year))
            logger.info("Current year of calender is located successfully")
            print(f"Current year of calender {current_year} is located successfully")
            print("target month",target_month)
            print("target year",target_year)
            if target_month == current_month  and current_year == target_year:
                break_loop = True

            if is_future == True:
                page.locator(".ui-datepicker-next").click()
            else:
                page.locator(".ui-datepicker-prev").click()

        date_value = page.locator("table[class='ui-datepicker-calendar'] tr td a")
        # expect(date_value).to_be_visible()
        count_day = date_value.count()
        page.wait_for_timeout(5000)
        print("total count of date is ",count_day)
        for i in range(count_day):
            value = date_value.nth(i).inner_text().lower()
            value = str(value)
            print("After type casting",type(value))
            print("values is",value)
            if target_day == value:
                print("Matching")
                try:
                    date_value.nth(i).click()
                    print("Clicked the date picker day")
                    logger.info("SELECTED the your taget date")
                except Exception as e:
                    print(e)
                    print("day is not pick")
                    raise
                break
            else:
                print("doesn't match")

        # print("All text :",date_value)
        logger.info("Calender is located successfully")






