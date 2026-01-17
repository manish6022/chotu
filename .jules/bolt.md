## 2024-07-22 - Remove Original Assets Post-Optimization

**Learning:** When optimizing assets like images, it's not enough to just add the optimized versions. Leaving the original, unoptimized files in the repository bloats the project and negates some of the performance benefits for fresh clones. Code reviewers may block changes if original assets are not removed.

**Action:** My optimization script should always include a cleanup step: after verifying the optimized assets work correctly, I must remove the original, larger files from the repository.
