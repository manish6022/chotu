
from playwright.sync_api import sync_playwright

def verify_lazy_loading():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        # Since this is a static site with no build process, we can load the file directly.
        # However, for lazy loading to be testable, we usually need a server.
        # Browsers might treat file:// protocol differently regarding lazy loading.
        # But we can at least check the attributes in the DOM.

        # Determine the absolute path to index.html
        import os
        cwd = os.getcwd()
        file_path = f"file://{cwd}/Pages/index.html"

        page.goto(file_path)

        # Verify that the 4th image has loading="lazy"
        # The images are inside .card .img__container img
        # We can select all images and check their attributes.

        images = page.locator(".card .img__container img").all()

        print(f"Found {len(images)} images.")

        # First 3 should NOT have loading="lazy" (or be "eager")
        for i in range(3):
            loading_attr = images[i].get_attribute("loading")
            print(f"Image {i+1} loading attribute: {loading_attr}")
            if loading_attr == "lazy":
                print(f"Error: Image {i+1} should not be lazy loaded.")

        # Images 4-9 SHOULD have loading="lazy"
        for i in range(3, len(images)):
            loading_attr = images[i].get_attribute("loading")
            decoding_attr = images[i].get_attribute("decoding")
            print(f"Image {i+1} loading attribute: {loading_attr}, decoding: {decoding_attr}")
            if loading_attr != "lazy":
                print(f"Error: Image {i+1} should be lazy loaded.")
            if decoding_attr != "async":
                print(f"Error: Image {i+1} should have decoding=async.")

        # Take a screenshot just to show the page renders
        page.screenshot(path="verification/lazy_loading_verification.png")
        print("Screenshot saved to verification/lazy_loading_verification.png")

        browser.close()

if __name__ == "__main__":
    verify_lazy_loading()
