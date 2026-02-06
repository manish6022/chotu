## 2025-02-06 - Image and CSS Transition Optimizations
**Learning:** Large images and generic transitions can significantly impact Core Web Vitals (LCP, CLS, FID) and main thread work. Explicit dimensions prevent CLS, and specific transitions avoid unnecessary style recalculations.
**Action:** Always include width/height on images, use fetchpriority for LCP assets, and prefer specific CSS transitions over 'all'.
