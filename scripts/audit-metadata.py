#!/usr/bin/env python3
"""Audit skill metadata for completeness and consistency.

Checks:
- Every skill directory has a SKILL.md.
- Frontmatter skills have name and description.
- Non-frontmatter skills have a Description section.
- Manifest entries match the actual skill directories.
- No empty descriptions in the manifest.
"""

import os
import sys
import json
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")
MANIFEST = os.path.join(ROOT, "manifests", "skills.json")

errors = []
warnings = []

# Load manifest
manifest_skills = []
if os.path.exists(MANIFEST):
    try:
        data = json.load(open(MANIFEST, encoding="utf-8"))
        manifest_skills = data.get("skills", [])
    except Exception as e:
        errors.append(f"INVALID MANIFEST JSON: {e}")
else:
    warnings.append("MANIFEST NOT FOUND: manifests/skills.json")

actual = sorted(
    d for d in os.listdir(SKILLS_DIR)
    if os.path.isdir(os.path.join(SKILLS_DIR, d)) and not d.startswith(".")
)

# Manifest vs filesystem
manifest_names = [s.get("name") for s in manifest_skills]
if set(manifest_names) != set(actual):
    missing = set(actual) - set(manifest_names)
    extra = set(manifest_names) - set(actual)
    if missing:
        errors.append(f"SKILLS MISSING FROM MANIFEST: {sorted(missing)}")
    if extra:
        errors.append(f"MANIFEST HAS UNKNOWN SKILLS: {sorted(extra)}")

# Manifest total
if os.path.exists(MANIFEST):
    try:
        data = json.load(open(MANIFEST, encoding="utf-8"))
        if data.get("total") != len(actual):
            warnings.append(f"MANIFEST total {data.get('total')} != actual {len(actual)}")
    except Exception:
        pass

# Per-skill metadata
for name in actual:
    path = os.path.join(SKILLS_DIR, name, "SKILL.md")
    if not os.path.exists(path):
        errors.append(f"MISSING SKILL.md: {name}")
        continue
    content = open(path, encoding="utf-8", errors="replace").read()
    if content.startswith("---"):
        fm = content.split("---", 2)[1] if "---" in content[3:] else ""
        if "name:" not in fm:
            errors.append(f"MISSING name (frontmatter): {name}")
        if "description:" not in fm:
            warnings.append(f"MISSING description (frontmatter): {name}")
    else:
        if "Description" not in content[:500] and "description" not in content[:500].lower():
            warnings.append(f"NO DESCRIPTION SECTION: {name}")

    # Manifest description empty check
    for s in manifest_skills:
        if s.get("name") == name and not s.get("description"):
            warnings.append(f"EMPTY MANIFEST DESCRIPTION: {name}")

print(f"Skills audited: {len(actual)}")
print(f"Errors: {len(errors)}")
print(f"Warnings: {len(warnings)}")
for e in errors:
    print(f"ERROR: {e}")
for w in warnings:
    print(f"WARN: {w}")

if errors:
    sys.exit(1)
