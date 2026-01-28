## 2024-07-16 - Lazy Loading Anti-Pattern

**Learning:** Applying `loading="lazy"` to all images, including those above the fold, is a performance anti-pattern. It can delay the loading of critical, visible content, which negatively impacts the Largest Contentful Paint (LCP) and degrades the user experience. My initial implementation caused a visual regression where the top-row images did not load.

**Action:** In the future, I will only apply `loading="lazy"` to images that are highly likely to be off-screen (below the fold) on initial page load. I must verify this with visual checks to ensure the LCP is not compromised.