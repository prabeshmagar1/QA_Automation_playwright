from playwright.sync_api import expect, Page
from QA_Automation_playwright.utils.logger import get_logger
import os

file_name = os.path.splitext(os.path.basename(__file__))[0]

logger, dir_name = get_logger(test_name = file_name)


def test_keyboard_press(page: Page):
  try:

    page.goto("http://testautomationpractice.blogspot.com/")
    logger.info("Browser is opened successfully")

    form1 = page.locator("#input1")
    logger.info("Form1 locator is located successfully")

    form1.focus()
    logger.info("Form1 is focused successfully")

    page.wait_for_timeout(2000)
    form1.press_sequentially("welcome")
    logger.info("Form1 is filled successfully")
    page.keyboard.press("Control+A")
    logger.info("Form1 field is selected successfully")
    page.keyboard.press("Control+C")
    logger.info("Form1 field is data is copied successfully")

    for i in range(2):
        page.keyboard.press("Tab")
        logger.info("Tab pressed is successfully")

    form2 = page.locator("#input2")
    logger.info("Foram2 locator is located successfully")

    form2.focus()
    logger.info("Form2 is focused successfully")

    page.wait_for_timeout(2000)
    page.keyboard.press("Control+V")
    logger.info("Control+V pressed successfully")
    page.keyboard.press("Control+A")
    logger.info("Control+A field is selected successfully")
    page.keyboard.press("Control+C")
    logger.info("Control+C field is data is copied successfully in form2")

    for i in range(2):
        page.keyboard.press("Tab")

    form3 = page.locator("#input3")
    logger.info("Foram3 locator is located successfully")

    form3.focus()
    logger.info("Form3 is focused successfully")

    page.wait_for_timeout(2000)
    form3.press_sequentially("welcome")
    logger.info("Form3 is filled successfully")

    expect(form2).to_have_value("welcome")
    logger.info("Validation  of the from3 is Passed successfully")

    expect(form3).to_have_value("welcome")
    logger.info("Validation of the from elements is passed successfully")

    page.keyboard.press("Tab")
    page.wait_for_timeout(2000)
    page.locator("#btn3").click()
    logger.info("Submit button is presses successfully")

    page.wait_for_timeout(2000)

  except Exception as e:
      logger.info("Test Failed : {str(e)}")
      raise

