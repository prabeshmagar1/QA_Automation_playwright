from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os


file_path = os.path.splitext(os.path.basename(__file__))[0]

logger, dir_name = get_logger(test_name =file_path)

def test_single_dropdown(page: Page):
    try:
        page.goto("https://testautomationpractice.blogspot.com/")
        logger.info("page is open successfully")

        # USING THE LABEL TO GET THE VALUE OF THE DROPDOWN
        # page.get_by_role("combobox", name="Country:").click()
        # page.locator("select[class='form-control']").select_option("United States", timeout=1000)
        # logger.info("page is open successfully")
        # page.wait_for_timeout(1000)

        # USING THE VALUE TO GET THE VALUE OF THE DROPDOWN
        # page.get_by_role("combobox", name="Country:").click()
        # page.locator("select[class='form-control']").select_option(value= "United States")
        # logger.info("page is open successfully")
        # page.wait_for_timeout(5000)
        # page.wait_for_load_state("networkidle")

        # USING THE INDEX TO GET THE VALUE OF THE DROPDOWN
        page.get_by_role("combobox", name="Country:").click()
        page.locator("select[class='form-control']").select_option(indeex=2)
        logger.info("page is open successfully")
        # page.wait_for_timeout(5000)
        # page.wait_for_load_state("networkidle")

        country_option = page.locator("#country>option")

        count_country = [text.strip() for text in country_option.all_text_contents()]
        logger.info(count_country)
        print ("ALl the list of the country list are :",count_country)

        for i in country_option:
            print ("country option are :",i)

        new_list = sorted(count_country)
        print("sorted country list are",new_list)

        if count_country == new_list:
            print("Country option are same and sorted order")
        else:
            print("Country option are not same and not sorted orde")



    except Exception as e:
        logger.info(f'Failed test {str(e)}')
        screen_path = os.path.join(dir_name, f'{file_path}.png')
        page.screenshot(path=screen_path)