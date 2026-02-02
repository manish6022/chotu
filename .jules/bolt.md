## 2026-02-02 - Verifying Lazy Loaded Images
**Learning:** Playwright's `full_page=True` screenshot method can capture blank spaces for images with `loading="lazy"` because the scrolling mechanism might happen faster than the browser's lazy-load trigger and network fetch, especially combined with `decoding="async"`.
**Action:** When verifying lazy-loaded images, explicit scroll-and-wait steps are more reliable than simple full-page screenshots.
