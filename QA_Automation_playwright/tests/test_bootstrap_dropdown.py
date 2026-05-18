from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger

import os
file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_log = get_logger(test_name=file_name)


def test_bootstrap_dropdown(page:Page):
    try:

        page.goto("https://opensource_demo.orangehrmlive.com/")
        logger.info("Browser and url is opened successfully")

        def handle_dialog(dialog):
            dialog.accept()

        page.on("dialog",handle_dialog)






    except Exception as e:
        raise e
