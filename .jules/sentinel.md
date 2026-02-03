## 2026-02-03 - CSP in Meta Tags Limitations
**Vulnerability:** Clickjacking risk due to lack of X-Frame-Options or frame-ancestors.
**Learning:** For static sites without a backend to set HTTP headers, CSP `frame-ancestors` directive is ignored when delivered via a `<meta>` tag.
**Prevention:** Use a hosting provider that allows custom HTTP headers to implement true clickjacking protection for static sites.
