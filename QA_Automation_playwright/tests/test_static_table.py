from playwright.sync_api import Page, expect
from QA_Automation_playwright.utils.logger import get_logger
import os

file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, logger_dir = get_logger(file_name)

def test_static_table(page:Page):
    try:

        page.goto("http://testautomationpractice.blogspot.com/")
        logger.info("Browser is opened successfully!")
        page.wait_for_timeout(3000)

        table = page.locator("table[name='BookTable'] tbody")
        table.scroll_into_view_if_needed()
        logger.info("page is scrolled in table successfully!")
        expect(table).to_be_visible()
        page.wait_for_timeout(3000)
        logger.info("Table is visible successfully!")


        rows = table.locator("tr")
        logger.info("Rows are selected successfully!")
        count_value = rows.count()
        expect(rows).to_have_count(count_value)
        logger.info(f"Count value is {str(count_value)}")
        expect(rows).to_have_count(count_value)
        logger.info("Rows are displayed successfully!")
        print("values count",count_value)
        # print(rows)

        #  GETTING THE VALUES OF THE ONLY SECOND ROW
        second_row = table.locator("tr").nth(2).locator("td")
        actual_values = second_row.all_text_contents()
        print("second row value", actual_values)
        logger.info(f"Second row value is {actual_values}")
        expect(second_row).to_have_text(['Learn Java', 'Mukesh', 'Java', '500'])
        for text in actual_values:
            print(text)
            logger.info(f"values of the second row are : {text}")

        # CHECKING THE VALUES OF THE SECOND ROW
        table_rows = rows.all()
        for row in table_rows[1:]:
            rows_value = row.locator("td")
            values = rows_value.all_text_contents()
            logger.info(f"Row  value is {values}")
            print(f"row value ", values)

        # GETTING THE BOOK NAME WHERE AUTHOR IS 'MUKESH'
        for row in table_rows[1:]:
            author = row.locator("td").nth(1)
            author_value = author.inner_text()
            print(f"Author value is {author_value}")
            logger.info(f"Author value is {author_value}")
            if author_value == "Mukesh":
                book = row.locator("td").nth(2)
                book_value = book.inner_text()
                print(f"Book value is {book_value}")
                logger.info(f"Book value is {book_value}")
                break

        # GETTING THE TOTAL PRICE OF BOOKS
        book_price = 0
        for row in table_rows[1:]:
            rows_value = row.locator("td").nth(3)
            row_value = row.locator("td").nth(0)
            book_name = row_value.inner_text()
            values = rows_value.inner_text()
            print(f"Book name {book_name} price is {values}.")
            logger.info(f"Book name is {book_name} price is {values}.")

            if book_name == "Java":
                author_name = row.locator("td").nth(1)
                author_value = author_name.inner_text()
                print(f"Author value is {author_value}")
                logger.info(f"Author value is {author_value}")
            book_price += int(values)
        print(f"Book price is {book_price}")
        logger.info(f"Total book price is {book_price}", )


        # getting the values of the header and rows
        for i in range(count_value):
            # getting the values of the only header
            if i==0:
                rows = table.locator("tr").nth(i)
                t_head = rows.locator("th")
                values = t_head.all_text_contents()
                print(f"row header {i}", values)
                logger.info(f"Table header is {i}{values}")

            else:

                # getting the values of the row except header
                rows = table.locator("tr").nth(i)
                t_head = rows.locator("td")
                values = t_head.all_text_contents()
                print(f"row {i}",values)
                logger.info(f"Table header is {i}{values}")






    except Exception as e:
        logger.error(f"Test Failed{str(e)}")
        screenshot_path = os.path.join(logger_dir, f"{file_name}.png")
        page.screenshot(path=screenshot_path)
        raise