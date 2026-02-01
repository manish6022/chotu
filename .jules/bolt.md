## 2025-05-15 - Optimizing Image Loading and CSS Transitions

**Learning:** Large unoptimized images without dimensions cause significant Layout Shift and delayed LCP. Explicit `width` and `height` in HTML combined with `height: auto` in CSS is essential for stability. Using `transition: all` is a common performance anti-pattern that triggers full layout/paint cycles on any property change; targeting specific compositor-only properties like `transform` and `box-shadow` is much more efficient.

**Action:** Always check for missing image dimensions and `transition: all` during the PROFILE phase. Use `fetchpriority="high"` for the LCP image and `loading="lazy"` for below-the-fold content.
