## 2025-05-14 - Security Headers for Static Sites
**Vulnerability:** Lack of defense-in-depth against XSS and data leakage in a static frontend without a backend server to set HTTP headers.
**Learning:** For static sites deployed without control over the hosting server's headers, `<meta http-equiv>` tags can be used to implement Content Security Policy (CSP) and Referrer Policy. This provides a baseline of protection when traditional HTTP headers cannot be configured.
**Prevention:** Implement a restrictive CSP via meta tags that whitelists only trusted external domains (e.g., Google Fonts) and explicitly controls referrer information.
