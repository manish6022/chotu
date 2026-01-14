## 2026-01-14 - Manual Image Optimization Required
**Learning:** This project is a static site with no build system. Images must be manually optimized (resized + WebP) and HTML updated manually.
**Action:** Use a script to process `Assets/` and update `index.html` `src` attributes whenever adding new images, as no automatic pipeline exists.
