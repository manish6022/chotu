## 2025-05-22 - Security Headers via Meta Tags
**Vulnerability:** Lack of defense-in-depth headers (CSP, Referrer-Policy) made the site more susceptible to XSS and data leakage.
**Learning:** In a static frontend-only environment, security policies must be defined in `<meta http-equiv>` tags. When using external resources like Google Fonts, the CSP must explicitly whitelist the specific domains (`fonts.googleapis.com` and `fonts.gstatic.com`).
**Prevention:** Always include a baseline CSP and Referrer-Policy in the main HTML template. For projects using Google Fonts, ensure `style-src https://fonts.googleapis.com` and `font-src https://fonts.gstatic.com` are included in the CSP.
