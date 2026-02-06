## 2025-05-14 - Implementing Security Headers via Meta Tags
**Vulnerability:** Missing Content-Security-Policy (CSP) and Referrer-Policy on a static site.
**Learning:** For static sites without server-side control, <meta> tags are the only way to implement CSP. However, certain directives like 'frame-ancestors' are not supported in meta tags and must be set via HTTP headers.
**Prevention:** Always include a basic CSP and Referrer-Policy in the <head> of index.html for static projects to provide a baseline layer of defense-in-depth.
