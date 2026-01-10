
from playwright.sync_api import sync_playwright
import os

def verify_images():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the local HTML file
        file_path = os.path.abspath("Pages/index.html")
        page.goto(f"file://{file_path}")

        # Take a screenshot
        page.screenshot(path="verification/index.png", full_page=True)

        # Verify attributes on images
        images = page.locator("img").all()
        for i, img in enumerate(images):
            src = img.get_attribute("src")
            width = img.get_attribute("width")
            height = img.get_attribute("height")
            decoding = img.get_attribute("decoding")
            loading = img.get_attribute("loading")

            print(f"Image {i}: src={src}, width={width}, height={height}, decoding={decoding}, loading={loading}")

            if not width or not height:
                print(f"Error: Image {i} missing width or height")

            if decoding != "async":
                print(f"Error: Image {i} missing decoding='async'")

            if i >= 3:
                if loading != "lazy":
                    print(f"Error: Image {i} (index {i}) should be lazy loaded but is '{loading}'")
            else:
                 # First 3 images should not have loading="lazy" (default is eager, so loading attribute might be None or 'eager')
                 if loading == "lazy":
                     print(f"Error: Image {i} (index {i}) should NOT be lazy loaded")

        browser.close()

if __name__ == "__main__":
    verify_images()
