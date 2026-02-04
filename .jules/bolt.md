## 2024-02-04 - Static Site Asset Optimization
**Learning:** In a static site without a build system (no package.json), asset optimization (resize/convert) must be done via ephemeral scripts rather than build plugins.
**Action:** Write python scripts using `Pillow` to process `Assets/` in place, then update HTML references manually or via script.
