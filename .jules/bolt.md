## 2024-02-02 - Static Site Image Optimization
**Learning:** This codebase is a static site without a build system. Image optimization requires custom scripts (e.g., Python/Pillow) to process assets and update HTML references. Standard HTML parsers destroy the deep, inconsistent indentation found in `Pages/index.html`.
**Action:** Use regex-based string replacement for HTML updates to preserve formatting. Always check for unused assets before batch processing to avoid processing dead code.
