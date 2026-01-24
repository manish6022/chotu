## 2026-01-24 - Static Asset Optimization Constraint
**Learning:** This project lacks a build system (no Webpack/Vite), so images are served directly from `Assets/`.
**Action:** Future image optimizations must be applied destructively or manually via scripts to the source files in `Assets/`, as there is no build step to process them.
