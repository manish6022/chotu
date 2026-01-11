## 2024-07-22 - Initial Page Load Bottleneck

**Learning:** The main page of this static application (`Pages/index.html`) eagerly loads a significant number of large, high-resolution images, totaling over 18MB. This creates a major performance bottleneck on the initial page load, impacting metrics like First Contentful Paint (FCP) and overall load time.

**Action:** Prioritize checking for native, low-risk browser optimizations like `loading="lazy"` on images, especially in image-heavy, static content pages. It provides a significant performance gain with minimal implementation effort and no risk of regression.
