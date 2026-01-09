## 2026-01-09 - Image Optimization & CLS Prevention
**Learning:** Large unoptimized images were the primary bottleneck (17.58MB). Replacing with resized WebP reduced size by 94% (to 1.02MB). Explicit width/height attributes are critical for CLS prevention when replacing images.
**Action:** Always resize and compress images before committing. Use `loading="lazy"` for below-fold images but keep above-fold eager to preserve LCP.
