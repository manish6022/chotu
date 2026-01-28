## 2024-07-23 - Initial Security Enhancement: Content Security Policy

**Vulnerability:** The application lacked a Content Security Policy (CSP), leaving it more susceptible to Cross-Site Scripting (XSS) and data injection attacks. Even on a static site, a missing CSP is a security gap.

**Learning:** This repository contains a purely static website with no JavaScript. This architectural constraint makes it possible to implement an extremely restrictive CSP (`script-src 'none'`), which is a significant security win. The key learning is to always verify the project's architecture before defining a CSP; a policy that is perfectly safe for a static site could completely break a JavaScript-dependent application.

**Prevention:** Future security work should continue to assume the site is static. However, if any client-side scripting is ever introduced, the CSP must be revisited immediately to grant appropriate permissions (e.g., `script-src 'self'`) to avoid breaking functionality.
