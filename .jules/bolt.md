## 2025-01-28 - Static Site Image Bloat
**Learning:** This static site lacks a build pipeline, leading to raw multi-megabyte images being committed.
**Action:** Always check `Assets/` size first in static projects. Use script-based optimization (WebP + Resize) as a manual step before PR.
