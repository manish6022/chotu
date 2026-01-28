## 2024-07-22 - The Power of Alt Text

**Learning:** Images without descriptive `alt` text are completely inaccessible to users who rely on screen readers. This is a critical accessibility issue that can prevent users from understanding the full context of the content. Simply having `alt=""` is not enough if the image conveys information.

**Action:** In future reviews of this codebase, I will prioritize checking all `<img>` tags for missing or empty `alt` attributes and add descriptive text that accurately reflects the image's content and purpose. This is a high-impact, low-effort improvement that should be a standard check.
