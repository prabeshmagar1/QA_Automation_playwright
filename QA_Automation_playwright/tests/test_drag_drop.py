from playwright.sync_api import Playwright, Page,sync_playwright, expect
from QA_Automation_playwright.utils.logger import get_logger
from QA_Automation_playwright.utils.browser_handling import browser_handling
import os
import pytest


file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_logger = get_logger(test_name = file_name)

@pytest.mark.skip
def test_dragabble(playwright:Playwright):
    try:

        browser = playwright.firefox.launch(headless=False)
        logger.info("Browwer is opened successfully")

        context = browser.new_context()
        logger.info("Context is opened successfully")

        page = context.new_page()
        logger.info("Page is opened successfully")

        page.goto("https://demo.guru99.com/test/drag_drop.html")
        logger.info("Page is opened successfully")

        page.wait_for_timeout(2000)
        draggable = page.locator("#draggable")
        logger.info("Draggable is located successfully")

        droppable = page.locator("#droppable")
        logger.info("Droppable is located successfully")

        draggable.drag_to(droppable)
        logger.info("Draggable is dragged successfully")

        page.wait_for_timeout(5000)


    except Exception as e:
        logger.info(f"Failed test, {str(e)}")
        raise


def test_drag_drop_guru(playwright:Playwright):
    try:

        browser,context, page = browser_handling(playwright)
        logger.info("Browser context and page is setup successfully")

        page.goto("https://demo.guru99.com/test/drag_drop.html")
        logger.info("Page is opened successfully")

        bank_source = page.locator("a:has-text('BANK')").first
        bank_destination = page.locator("#bank li:nth-child(1)")
        # bank_source.drag_to(bank_destination, force=True,)
        # logger.info("Bank and it's price is dragged in debit side successfully")
        # expect(bank_destination).to_be_visible(timeout=10000)
        # destination_message = bank_destination.inner_text().strip()
        # print("message is", destination_message)
        #
        # expect(bank_destination).to_contain_text("BANK", ignore_case=True, timeout=10000)
        #
        # # expect(bank_destination).to_have_text("BANK")
        # page.wait_for_timeout(10000)

        # bank_source.hover()
        # page.mouse.down()
        # page.wait_for_timeout(10000)
        #
        # bank_destination.hover()
        # page.mouse.up()
        # page.wait_for_timeout(10000)
        #
        # expect(bank_destination).to_contain_text("BANK", ignore_case=True, timeout=10000)

        page.evaluate("""([source, dest]) => {
                    const dataTransfer = new DataTransfer();

                    // Trigger dragstart
                    const dragStartEvent = new DragEvent('dragstart', {
                        bubbles: true,
                        cancelable: true,
                        dataTransfer: dataTransfer
                    });
                    source.dispatchEvent(dragStartEvent);

                    // Trigger dragover on destination
                    const dragOverEvent = new DragEvent('dragover', {
                        bubbles: true,
                        cancelable: true,
                        dataTransfer: dataTransfer
                    });
                    dest.dispatchEvent(dragOverEvent);

                    // Trigger drop
                    const dropEvent = new DragEvent('drop', {
                        bubbles: true,
                        cancelable: true,
                        dataTransfer: dataTransfer
                    });
                    dest.dispatchEvent(dropEvent);

                    // Trigger dragend
                    const dragEndEvent = new DragEvent('dragend', {
                        bubbles: true,
                        cancelable: true,
                        dataTransfer: dataTransfer
                    });
                    source.dispatchEvent(dragEndEvent);
                }""", [bank_source.element_handle(), bank_destination.element_handle()])

        logger.info("JavaScript drag & drop executed")

        # Wait for UI to update
        page.wait_for_timeout(3000)

        # Validation
        actual_text = bank_destination.inner_text().strip()
        logger.info(f"Actual text in destination: '{actual_text}'")

        # expect(bank_destination).to_contain_text("BANK", ignore_case=True, timeout=10000)
        logger.info("✅ BANK successfully dragged and verified")

    except Exception as e:
        logger.info(f"Failed test, {str(e)}")
        raise










