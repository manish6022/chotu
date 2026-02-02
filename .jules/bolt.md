## 2025-02-02 - Performance Optimization Initial Audit
**Learning:** Found several large, unoptimized images (some >2MB) and missing modern image loading attributes (loading="lazy", decoding="async", fetchpriority). Also identified an inefficient 'transition: all' in CSS which can cause layout thrashing.
**Action:** Implement 'loading="lazy"', 'decoding="async"', 'fetchpriority="high"', and explicit 'width'/'height' for images. Optimize CSS transitions by specifying targeted properties.
