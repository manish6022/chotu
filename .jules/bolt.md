## 2025-01-31 - [Initial Audit]
**Learning:** Found large unoptimized images (up to 3MB each, 18MB total) in a static site. Without image manipulation tools, the best approach is using browser-level optimizations like `loading="lazy"`, `decoding="async"`, and `fetchpriority`.
**Action:** Implement these attributes to improve initial load time and LCP.
