## 2024-07-23 - Eager-loading of large images in main content
**Learning:** The initial page load was slowed down by numerous large, high-resolution JPG images being loaded eagerly, even when they were far below the fold. This is a common and significant performance bottleneck.
**Action:** Always check for images loaded in long lists or outside the initial viewport and apply `loading="lazy"` to them. This is a simple, native browser feature that provides a significant performance boost with minimal risk.
