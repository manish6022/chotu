
from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the file locally
        file_path = os.path.abspath('Pages/index.html')
        page.goto(f'file://{file_path}')

        # Check image attributes
        images = page.locator('img')
        count = images.count()
        print(f"Found {count} images")

        for i in range(count):
            img = images.nth(i)
            src = img.get_attribute('src')
            width = img.get_attribute('width')
            height = img.get_attribute('height')
            decoding = img.get_attribute('decoding')
            loading = img.get_attribute('loading')

            print(f"Image {i+1} ({src}): width={width}, height={height}, decoding={decoding}, loading={loading}")

            if not width or not height:
                print(f"ERROR: Image {i+1} missing width/height")
            if decoding != 'async':
                print(f"ERROR: Image {i+1} missing decoding='async'")

            # Check loading='lazy' for 4th image onwards (index 3+)
            if i >= 3:
                if loading != 'lazy':
                     print(f"ERROR: Image {i+1} (below fold) missing loading='lazy'")
            else:
                if loading == 'lazy':
                    print(f"WARNING: Image {i+1} (above fold) has loading='lazy' (might affect LCP)")

        # Take a screenshot
        page.screenshot(path='verification/screenshot.png', full_page=True)
        browser.close()

if __name__ == '__main__':
    run()
