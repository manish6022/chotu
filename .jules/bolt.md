## 2024-05-22 - Unused Assets & Indentation
**Learning:** The codebase contained unused image assets (`kobby-mendez...`) which I processed unnecessarily. Also, HTML indentation for images was unusually deep (30 spaces), requiring regex instead of standard parsers.
**Action:** Always grep for asset usage before processing. Use regex for HTML updates when preservation of exact whitespace is critical.
