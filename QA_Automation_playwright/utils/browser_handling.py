from playwright.sync_api import Playwright, sync_playwright


def browser_handling(playwright:Playwright):
    try:
        browser = playwright.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        print("Browser setup is completed successfully")

        return browser, context, page

    except Exception as err:
        print(err)
        raise