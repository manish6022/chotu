## 2026-02-03 - HTML Indentation Fragility
**Learning:** `Pages/index.html` relies on deep, inconsistent indentation (up to 30 spaces) which standard parsers (BeautifulSoup) destroy, creating massive, distracting diffs.
**Action:** Use Regex or careful string replacement for targeted edits in this file to preserve the existing structure, rather than re-parsing the document.
