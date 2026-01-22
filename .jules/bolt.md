# BOLT'S JOURNAL - CRITICAL LEARNINGS ONLY

## 2024-05-23 - [Image Optimization & Lazy Loading]
**Learning:** Significant performance gains achieved by resizing massive source images (>3000px) to display targets (800px) and converting to WebP. Added explicit dimensions to prevent CLS.
**Action:** Always check source asset dimensions against rendered size. Use WebP for modern browser support.
