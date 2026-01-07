## 2024-01-07 - Huge Unoptimized Images
**Learning:** The `Assets` directory contains 17.5MB of high-resolution images, but they are displayed in small cards. No image optimization pipeline exists.
**Action:** Always check `Assets` size first. Future optimizations should involve resizing/compressing these images if tools become available, or using a CDN with image transformation. For now, lazy loading is critical.
