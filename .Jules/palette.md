# Palette's UX Journal

This journal records critical UX and accessibility learnings from working on the project.

## 2025-05-14 - Accessibility of Interactive Cards
**Learning:** Elements that look and behave like buttons or links (e.g., cards with hover effects and `cursor: pointer`) are invisible to keyboard users and screen readers if they lack semantic meaning and focusability.
**Action:** Always add `tabindex="0"`, appropriate ARIA roles/labels, and `:focus-visible` styles to match hover effects for non-native interactive elements.

## 2025-05-14 - Redundant ARIA Labels
**Learning:** Adding `aria-label` to a container that already contains descriptive semantic elements (like `<h3>` and `<img>` with `alt` text) can cause screen readers to announce the information multiple times, creating a noisy experience.
**Action:** Use `aria-label` sparingly on containers. If the children already describe the purpose, the label might be unnecessary unless you need to provide a unique context that the content doesn't already provide.
