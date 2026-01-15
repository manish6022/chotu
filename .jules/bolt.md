## 2026-01-15 - Unused Assets Confusion
**Learning:** Unused assets in the repository can create confusion during bulk optimizations (like image conversion), as they are processed but not referenced in code, leading to apparent regressions or inconsistencies.
**Action:** Before bulk processing assets, grep the codebase to verify which assets are actually in use, or clean up unused assets first.
