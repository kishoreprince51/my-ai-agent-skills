#!/usr/bin/env python3
"""Validate skill structure."""
import os, sys

errors = []
warnings = []
skills_dir = os.path.join(os.path.dirname(__file__), '..', 'skills')
skills = sorted(os.listdir(skills_dir))

for skill in skills:
    skill_path = os.path.join(skills_dir, skill)
    if not os.path.isdir(skill_path):
        continue
    skill_md = os.path.join(skill_path, 'SKILL.md')
    if not os.path.exists(skill_md):
        errors.append(f"MISSING SKILL.md: {skill}")
        continue
    with open(skill_md, encoding='utf-8', errors='replace') as f:
        content = f.read()
    if not content.strip():
        errors.append(f"EMPTY SKILL.md: {skill}")
        continue
    # Check for either YAML frontmatter or Description/Instructions format
    has_frontmatter = content.startswith('---')
    has_desc = "Description" in content[:500] or "description :" in content[:500] or "description:" in content[:500]
    has_instr = 'Instructions' in content
    if not (has_frontmatter or has_desc):
        warnings.append(f"NO RECOGNIZED FORMAT: {skill}")
    if has_frontmatter:
        parts = content.split('---', 2)
        if len(parts) < 3:
            warnings.append(f"INCOMPLETE FRONTMATTER: {skill}")
        else:
            fm = parts[1]
            if 'name:' not in fm:
                errors.append(f"MISSING name: {skill}")
            if 'description:' not in fm:
                warnings.append(f"MISSING description: {skill}")
    elif not has_desc:
        warnings.append(f"NO DESCRIPTION: {skill}")
    if not has_instr and not has_frontmatter:
        warnings.append(f"NO INSTRUCTIONS: {skill}")

print(f"Skills checked: {len(skills)}")
print(f"Errors: {len(errors)}")
print(f"Warnings: {len(warnings)}")
for e in errors:
    print(f"ERROR: {e}")
for w in warnings:
    print(f"WARN: {w}")

if errors:
    sys.exit(1)
