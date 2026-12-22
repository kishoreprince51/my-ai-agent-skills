#!/usr/bin/env python3
"""Check local links in Markdown files.

Scans all .md files and verifies that relative file links point to existing paths.
External (http/https) links are not validated.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

errors = []
checked = 0

md_files = []
for dirpath, _, files in os.walk(ROOT):
    if ".git" in dirpath.split(os.sep):
        continue
    for fn in files:
        if fn.endswith(".md"):
            md_files.append(os.path.join(dirpath, fn))

link_re = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

for md in md_files:
    rel = os.path.relpath(md, ROOT)
    with open(md, encoding="utf-8", errors="replace") as f:
        content = f.read()
    for m in link_re.finditer(content):
        target = m.group(2).strip()
        # Skip external, anchors, mailto
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        # Strip anchor
        target = target.split("#")[0]
        if not target:
            continue
        checked += 1
        # Resolve relative to the md file's directory
        base = os.path.dirname(md)
        resolved = os.path.normpath(os.path.join(base, target))
        if not os.path.exists(resolved):
            errors.append(f"BROKEN LINK in {rel}: {target}")

print(f"Markdown files scanned: {len(md_files)}")
print(f"Local links checked: {checked}")
print(f"Errors: {len(errors)}")
for e in errors:
    print(f"ERROR: {e}")

if errors:
    sys.exit(1)
