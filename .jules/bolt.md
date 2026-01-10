## 2024-05-22 - [Image Optimization Discrepancy]
**Learning:** The memory stated that images were already resized to 800px, but they were actually full-resolution Unsplash images (3000px+). Always verify "known facts" about the codebase state with actual file checks (`ls -l`, `du -h`, or scripts).
**Action:** When optimizing assets, first measure their current state to establish a baseline, even if documentation claims they are already optimized.
