# Bolt's Journal

## 2024-05-22 - Missing Image Dimensions
**Learning:** The project uses high-resolution images but lacks explicit `width` and `height` attributes on `<img>` tags. This causes Cumulative Layout Shift (CLS) and makes it harder for the browser to allocate space before the image loads.
**Action:** Always add `width` and `height` attributes to `<img>` tags, matching the source image's intrinsic dimensions. This is crucial for CLS and allows the browser to calculate aspect ratios correctly.

## 2024-05-22 - Lazy Loading Strategy
**Learning:** For a grid layout, "below the fold" depends on the screen size. A safe strategy is to lazy load images that are below the fold on the largest screen (Desktop), but also consider mobile where the fold is much higher. However, to be conservative and safe, lazy loading from the 4th image onwards is a good balance for this specific 3-column desktop layout, ensuring the LCP candidates (first row) are eager loaded.
**Action:** Apply `loading="lazy"` to images starting from the index that falls below the fold on the primary desktop view, while being mindful of mobile.
