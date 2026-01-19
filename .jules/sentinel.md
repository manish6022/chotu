## 2024-07-25 - Content Security Policy (CSP) Implementation

**Vulnerability:** The application lacked a Content Security Policy, leaving it more susceptible to Cross-Site Scripting (XSS) and other content injection attacks.

**Learning:** Even for a simple, static website, a CSP is a vital defense-in-depth security layer. The initial attempt with `script-src 'none'` was overly restrictive and would have broken any future JavaScript functionality. The key learning was to carefully audit all external resources (like Google Fonts) and create a policy that is as restrictive as possible without breaking legitimate features. The final policy (`default-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; script-src 'self'; object-src 'none'`) provides a strong baseline.

**Prevention:** All new web projects, regardless of their initial simplicity, should include a baseline CSP. The policy should be reviewed and updated whenever new external resources or scripts are added.
