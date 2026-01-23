## 2024-05-23 - Manual Asset Optimization
**Learning:** This project lacks a build system, leading to unoptimized assets (e.g., 3MB images) being checked in directly.
**Action:** Always check `Assets/` for raw files and optimize them manually (resize + convert to WebP) before updating HTML references.
