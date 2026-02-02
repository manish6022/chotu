## 2025-05-15 - Rigid CSP Brittleness in Static Projects
**Vulnerability:** Lack of defense-in-depth headers (CSP/Referrer-Policy).
**Learning:** Initially implementing `script-src 'none'` for a seemingly script-less static site can be overly brittle. Even if the current HTML has no `<script>` tags, the project environment (pnpm, build commands) suggests a JavaScript-centric workflow where future scripts or build-time injections are likely.
**Prevention:** Default to `script-src 'self'` instead of `'none'` to provide security while maintaining compatibility with standard development patterns, unless absolute script-less state is a project requirement.
