## 2026-01-20 - Manual Image Optimization in Static Site
**Learning:** This static site lacks a build system (no package.json), meaning high-res images (3MB+) in `Assets/` are served directly, causing massive performance bottlenecks.
**Action:** Always verify asset sizes. Manually optimize images (WebP, resize to max rendering width) and verify usage (remove unused) using temporary scripts before submission. Preserve `Assets/Output/` as it's used in documentation.
