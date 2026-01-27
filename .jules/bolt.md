## 2024-05-22 - Verification of Lazy Loading
**Learning:** When verifying lazy loading images via `file://` protocol in Playwright, `scroll_into_view_if_needed()` is essential. Images with `loading="lazy"` might not load until scrolled into view, even if `file://` usually loads fast.
**Action:** Always include scrolling logic in verification scripts for lazy-loaded images.
