## 2025-01-24 - Static Asset Management
**Learning:** The project relies on manual asset management without a build pipeline. Large unoptimized images were committed directly to the repo.
**Action:** When optimizing images, use ephemeral scripts (e.g., Python/Pillow) to process assets in-place, ensuring to update HTML references and clean up original files to prevent bloat.
