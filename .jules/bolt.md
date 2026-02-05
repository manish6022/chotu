## 2026-02-05 - [Manual Image Optimization Pipeline]
**Learning:** The project lacks a build system, so images are committed directly. Previous images were raw camera exports (3-5MB), causing massive performance issues.
**Action:** Always check `Assets/` for raw images. Use scripts to optimize them before commit, as there is no CI/CD to do it.
