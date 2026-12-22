#!/usr/bin/env python3
"""Validate skill structure and metadata.

Checks every skill directory under skills/ for:
- A SKILL.md file.
- Non-empty instructions.
- Recognized metadata (YAML frontmatter or Description/Instructions format).
- Required fields (name, description) where applicable.
- Consistent folder and skill names.
- No duplicate skill names.
"""

import os
import sys
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")

errors = []
warnings = []
skill_names = []


def extract_frontmatter(content):
    if not content.startswith("---"):
        return None
    parts = content.split("---", 2)
    if len(parts) < 3:
        return None
    return parts[1]


def validate_skill(name):
    skill_path = os.path.join(SKILLS_DIR, name)
    if not os.path.isdir(skill_path):
        return
    skill_md = os.path.join(skill_path, "SKILL.md")
    if not os.path.exists(skill_md):
        errors.append(f"MISSING SKILL.md: {name}")
        return
    with open(skill_md, encoding="utf-8", errors="replace") as f:
        content = f.read()
    if not content.strip():
        errors.append(f"EMPTY SKILL.md: {name}")
        return

    fm = extract_frontmatter(content)
    has_frontmatter = fm is not None
    has_desc = ("description" in content[:500].lower()) or ("Description" in content[:500])
    has_instr = ("Instructions" in content) or ("#" in content)

    if not (has_frontmatter or has_desc):
        warnings.append(f"NO RECOGNIZED FORMAT: {name}")

    if has_frontmatter:
        if "name:" not in fm:
            errors.append(f"MISSING name: in frontmatter: {name}")
        else:
            m = re.search(r"^name:\s*(.+)$", fm, re.M)
            if m:
                fm_name = m.group(1).strip().strip('"').strip("'")
                if fm_name and fm_name != name:
                    warnings.append(f"NAME MISMATCH: folder '{name}' vs frontmatter '{fm_name}'")
        if "description:" not in fm:
            warnings.append(f"MISSING description: in frontmatter: {name}")
    else:
        if not has_desc:
            warnings.append(f"NO DESCRIPTION: {name}")
        if not has_instr:
            warnings.append(f"NO INSTRUCTIONS: {name}")

    skill_names.append(name)


def main():
    if not os.path.isdir(SKILLS_DIR):
        print("ERROR: skills/ directory not found")
        sys.exit(1)

    for name in sorted(os.listdir(SKILLS_DIR)):
        if name.startswith("."):
            continue
        validate_skill(name)

    # Duplicate check (folder names are unique by filesystem, but check manifest too)
    if len(skill_names) != len(set(skill_names)):
        errors.append("DUPLICATE SKILL NAMES DETECTED")

    print(f"Skills checked: {len(skill_names)}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    for e in errors:
        print(f"ERROR: {e}")
    for w in warnings:
        print(f"WARN: {w}")

    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
