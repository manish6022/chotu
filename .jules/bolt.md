## 2025-01-26 - Image Optimization & Payload Reduction
**Learning:** The initial page payload was ~17.6MB due to full-resolution unoptimized images. Using Python/Pillow to resize to display width (800px) and convert to WebP reduced the payload to 0.74MB (95.8% reduction).
**Action:** Always check for unoptimized assets in static sites; huge wins are often low-hanging fruit.
