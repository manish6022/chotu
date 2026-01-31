# Palette's Journal - Food Website UX & Accessibility

## 2024-05-24 - Semantic Headings and Keyboard Accessibility
**Learning:** Static product grids often look interactive due to hover effects, but without proper semantics (headings) and keyboard focus states (tabindex, focus-visible), they are invisible to screen readers and unusable for keyboard-only users.
**Action:** Always audit for interactive-looking elements that lack `tabindex` and ensure product titles use appropriate heading levels rather than generic paragraph tags.
