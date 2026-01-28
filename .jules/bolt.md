
## 2024-05-22 - [File Truncation with Open]
**Learning:** Using `open(path, 'w').write(open(path, 'r').read())` in a single statement causes file truncation because `open(path, 'w')` is evaluated (clearing the file) before the read operation occurs.
**Action:** Always read the content into a variable first, or use `r+` mode, or verify the order of operations carefully. When using CLI one-liners, separate the read and write steps.
