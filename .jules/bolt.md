## 2025-02-04 - Manual Asset Management
**Learning:** The project lacks a build system or asset pipeline (no `package.json`, generic static site), leading to raw, multi-megabyte images being served directly.
**Action:** Future optimizations must rely on ephemeral Python scripts for asset processing rather than adding build dependencies, maintaining the simple architecture while solving the bottleneck.
