## 2024-05-22 - Raw Asset Bloat
**Learning:** The `Assets/` directory contained raw, unoptimized images totaling ~18MB, severely impacting load time. The codebase lacks an automated build pipeline for image optimization.
**Action:** Always check `Assets/` for raw files and run optimization scripts (resize + WebP) manually if no build system exists. Ensure unused assets are pruned before optimization to avoid waste.
