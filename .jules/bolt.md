## 2024-05-22 - Manual Image Optimization Workflow
**Learning:** This environment lacks an automated build pipeline for image optimization. Using a temporary Python script with `Pillow` to convert images to WebP and extract dimensions allows for significant performance gains (format + CLS prevention) without external dependencies or build steps.
**Action:** When optimizing images, create a temporary script to generate WebP assets and print dimensions for HTML updates, then clean up the script.
