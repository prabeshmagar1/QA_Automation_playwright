from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger

import os
file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, log_dir = get_logger(file_name)

def test_multisector_dropdown(page: Page):
    try:
        page.goto("http://testautomationpractice.blogspot.com/")
        logger.info("Browser is opened successfully!")
        page.wait_for_timeout(3000)

        # select the multiple option by the element name
        element  = page.locator("#colors").select_option(["Red","Blue","Green","white"])
        # page.scroll_into_view_if_needed()
        page.evaluate("window.scrollBy(0,550)")
        logger.info("Multiple items are selected successfully!")
        page.wait_for_timeout(3000)

        # select the multiple option by values
        page.locator("#colors").select_option(value=['Red','Blue','Green'])
        logger.info("Multiple items are selected by value successfully!")
        page.wait_for_timeout(3000)

        # select the multiple option by index
        page.locator("#colors").select_option(index=[1,3,5])
        logger.info("Multiple items are selected by index successfully!")
        page.wait_for_timeout(3000)


        # Dropdown are sorted order or not
        v1 = page.locator("#colors>option")
        colors_value = [text.strip() for text in v1.all_text_contents()]
        logger.info("Values are strip successfully!")
        print(colors_value)
        original_list = colors_value.copy()
        logger.info("Creating the copy of the original list!")
        sorted_list = sorted(colors_value)
        logger.info("Colors list are sorted successfully!")

        if original_list == sorted_list:
            logger.info("Dropdown options are sorted successfully!")
            print("Sorted are equal")
        else:
            logger.info("Dropdown options are not sorted successfully!")
            print("Sorted are not equal")

        animals = page.locator("#animals").select_option(index=[2,4,6])
        logger.info("Animals list are selected successfully")
        page.wait_for_timeout(3000)

        v2 = page.locator("#animals>option")

        animals_value = [text.strip() for text in v2.all_text_contents()]
        print(animals_value)
        logger.info("Animals values are strip successfully!")
        animals_list = animals_value.copy()
        sorted_list = sorted(animals_value, reverse=False)
        logger.info("Animals list is sorted successfully!")

        if animals_list == sorted_list:
            logger.info("Dropdown options are sorted successfully!")
            print("Sorted are equal")
        else:
            logger.info("Dropdown options are not sorted successfully!")
            print("Sorted are not equal")

    except Exception as e:
        logger.error(f"Test Error {str(e)}")
        screenshot_path = os.path.join(log_dir, f"{file_name}.png")
        page.screenshot(path=screenshot_path)
