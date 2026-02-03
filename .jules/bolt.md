## 2025-05-14 - Optimizing Static Image Assets
**Learning:** High-resolution unoptimized images (~18MB total) without dimensions caused significant Cumulative Layout Shift (CLS) and slow Largest Contentful Paint (LCP).
**Action:** Use explicit `width`/`height` attributes, `decoding="async"`, and strategically combine `fetchpriority="high"` for above-the-fold content with `loading="lazy"` for below-the-fold content. Also, use specific CSS properties for transitions to avoid layout thrashing.
