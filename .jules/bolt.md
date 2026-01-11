## 2024-01-11 - Manual Image Optimization
**Learning:** The project lacks an automated build pipeline for image optimization. Large images were causing performance issues.
**Action:** Use temporary Python scripts with Pillow to resize images manually. Ensure all `<img>` tags have explicit `width` and `height` attributes to prevent CLS, and use `loading="lazy"` for below-the-fold images.
