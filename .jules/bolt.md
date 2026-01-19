## 2026-01-19 - Manual Asset Optimization Workflow
**Learning:** The project lacks an automated build pipeline, meaning image optimizations (WebP conversion, resizing) must be done via temporary scripts. The original assets were significantly unoptimized (multiple MBs), creating a massive performance bottleneck.
**Action:** When adding new images, always create a temporary script to resize and convert them to WebP, and ensure HTML references include explicit dimensions to prevent CLS.
