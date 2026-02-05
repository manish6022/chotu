## 2025-02-05 - Optimizing Image Loading and CSS Transitions
**Learning:** Combining multiple small optimizations (fetchpriority, decoding="async", loading="lazy", and explicit width/height) significantly improves both LCP and CLS. Also, specific CSS transitions are more efficient than 'transition: all' because they reduce the work the browser has to do on every frame of the animation.
**Action:** Always check for these image attributes and 'transition: all' in future tasks.
