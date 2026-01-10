
from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        # Use absolute path to index.html
        cwd = os.getcwd()
        page.goto(f'file://{cwd}/Pages/index.html')

        # Verify title
        assert page.title() == 'Chotu'

        # Take full page screenshot
        page.screenshot(path='verification/after_optimization.png', full_page=True)

        # Verify image attributes (basic check)
        img = page.locator('img').nth(0)
        assert img.get_attribute('width') == '800'
        assert img.get_attribute('height') == '1200'
        assert img.get_attribute('decoding') == 'async'

        print('Verification script finished successfully.')
        browser.close()

if __name__ == '__main__':
    run()
