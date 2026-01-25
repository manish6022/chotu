## 2024-07-25 - Foundational Accessibility Gaps

**Learning:** The main page contained numerous `<img>` tags without descriptive `alt` attributes. This indicates a foundational gap in accessibility practices within the codebase, as even purely decorative images should have `alt=""`. For informative images, the omission is a critical accessibility failure.

**Action:** In the future, I will proactively check for missing `alt` attributes on all images when observing the codebase, as it's a likely area for improvement. I will prioritize adding descriptive `alt` text to informative images as a high-impact, low-effort UX enhancement.