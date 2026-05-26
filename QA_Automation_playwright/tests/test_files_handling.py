from playwright.sync_api import Playwright, expect
from QA_Automation_playwright.utils.logger import get_logger
from QA_Automation_playwright.utils.browser_handling import browser_handling
import os
import pytest
from pathlib import Path

file_name = os.path.splitext(os.path.basename(__file__))[0]
logger, dir_name  = get_logger(__name__)


path = '../uploads/test.txt'
path1 = '../uploads/file-example_PDF_1MB.pdf'

@pytest.mark.skip
def test_files_single(playwright:Playwright):
  try:
        setup = browser_handling(playwright)
        browser = setup[0]
        logger.info("opened the browser for the testing.")
        context = setup[1]
        logger.info("clicking the upload button")
        page = setup[2]
        logger.info("clicking the upload button")

        page.wait_for_timeout(2000)
        page.locator("#singleFileInput").set_input_files(path)
        logger.info("Files from the uploads folder is uploaded successfully")

        page.get_by_role('button', name='Upload Single File').click()
        logger.info("Clicking the upload button")

        page.wait_for_timeout(3000)

  except Exception as e:
          logger.error(f"Failed test {e}")
          raise


@pytest.mark.skip
def test_files_multiple(playwright:Playwright):
        try:
                setup = browser_handling(playwright)
                browser = setup[0]
                logger.info("opened the browser for the testing.")
                context = setup[1]
                logger.info("clicking the upload button")
                page = setup[2]
                logger.info("clicking the upload button")

                page.goto("https://testautomationpractice.blogspot.com/")
                logger.info("opened the required browser for the testing.")

                page.wait_for_timeout(2000)
                value  = page.locator("#multipleFilesInput").set_input_files([path,path1])
                print("value",value)

                page.get_by_text("Upload Multiple Files").click()
                logger.info("Clicking the upload button")
                page.wait_for_timeout(3000)

                message = page.locator("p#multipleFilesStatus")
                message_value = message.inner_text().strip()
                print("message_value",message_value)
                values = "file-example_PDF_1MB.pdf test.txt"
                if "file-example_PDF_1MB.pdf" in message_value and "test.txt" in message_value:
                        logger.info("file example_PDF_1MB.pdf test.txt")
                        print("file example_PDF_1MB.pdf test.txt are uploaded")
                else:
                        logger.info("Files are not attached")
                        print("Files are not attached")


        except Exception as e:
                logger.error(f"Failed test {e}")
                raise


def test_files_download(playwright:Playwright):
        try:
                setup = browser_handling(playwright)
                browser = setup[0]
                logger.info("opened the browser for the testing.")
                context = setup[1]
                logger.info("clicking the upload button")
                page = setup[2]
                logger.info("clicking the upload button")

                page.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html")
                logger.info("opened the required browser for the testing.")

                textarea = page.locator("textarea#inputText")
                logger.info("Textarea is captured successfully")
                textarea.scroll_into_view_if_needed()

                textarea.fill("Here is a chunk of random placeholder text for your testing and layout needs")
                logger.info("textarea is filled successfully")

                expect(textarea).to_have_value("Here is a chunk of random placeholder text for your testing and layout needs")
                logger.info("textarea validation is successfully")

                page.locator("button#generateTxt").click()
                logger.info("Clicking the button for the download button")

                page.wait_for_timeout(2000)
                message = page.locator("a:has-text('Download Text File')")
                expect(message).to_be_visible()
                logger.info("download button is visible for the download button")

                project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                print("Project root is ", project_root)

                actual_path = os.path.join(project_root,"downloads")
                print("Actual path is ", actual_path)
                os.makedirs(actual_path, exist_ok= True)
                logger.info("Mapping the path of the downloads folder")

                final_path = os.path.join(actual_path,"text.txt")
                print("Final path is ", final_path)
                logger.info("Mapping the path of the downloads files")

                page.on("download", lambda download : download.save_as(final_path))
                message.click()
                print("Files is downloaded successfully")
                page.wait_for_timeout(3000)


                pdf_download = page.locator("#generatePdf")
                logger.info("Download the files are the PDF. format.")
                pdf_download.click()
                logger.info("Generate and Download PDF file button is clicked")

                pdf_button = page.locator("#pdfDownloadLink")
                expect(pdf_button).to_have_text("Download PDF File")
                logger.info("validation is fine")

                project_root = Path(__file__).parent.parent
                print("Files root directory is ", project_root)

                folder_path = project_root/"downloads"
                file_path = folder_path/"test.pdf"

                def download_pdf(download):
                        download.save_as(file_path)
                        logger.info("Download PDF is saved successfully")

                page.on("download", download_pdf)
                logger.info("Files is downloaded successfully in the required path")

                pdf_button.click()
                logger.info("PDF files is downloaded successfully")

                context.close()
                playwright.stop()


        except Exception as e:
                logger.error(f"Failed test {e}")
                raise
