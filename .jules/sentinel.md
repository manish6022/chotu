## 2024-07-25 - Initial CSP Implementation for Static Site
**Vulnerability:** The application lacked a Content Security Policy (CSP), creating a potential risk for Cross-Site Scripting (XSS) attacks. Without a CSP, the browser has no instruction on which sources of content (scripts, styles, fonts) are trusted, making it easier for a malicious script to be executed.

**Learning:** For a static website with no build process, a CSP can be effectively implemented directly in the HTML using a `<meta>` tag. It's crucial to identify all legitimate external resources (like Google Fonts) and whitelist their domains (`fonts.googleapis.com`, `fonts.gstatic.com`) to prevent breaking the site's appearance or functionality. Starting with a restrictive `default-src 'self'` is a strong security baseline.

**Prevention:** All new HTML pages should include a restrictive CSP meta tag by default. When adding new external resources, the CSP must be updated to explicitly whitelist the required domains, adhering to the principle of least privilege.
