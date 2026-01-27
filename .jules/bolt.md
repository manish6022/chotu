## 2024-05-21 - Unoptimized Image Loading

**Learning:** The `Assets/` directory contains multiple large images (some >2MB) that are loaded eagerly, regardless of their position on the page. This is a primary performance bottleneck, significantly slowing down initial page load.

**Action:** Prioritize optimizing image loading. For images below the fold, apply `loading="lazy"`. For critical, above-the-fold images, ensure they are appropriately sized and compressed. Avoid applying `loading="lazy"` to LCP candidate images.
