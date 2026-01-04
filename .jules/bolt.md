## 2024-01-04 - [Unoptimized Images]
**Learning:** The application serves massive (1-3MB) unoptimized images directly, causing significant bandwidth usage and slow load times.
**Action:** Implementing `loading="lazy"` for below-the-fold images is a critical first step to mitigate impact without external image processing tools.
