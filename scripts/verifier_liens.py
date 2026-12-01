#!/usr/bin/env python3
"""Vérifie les liens Markdown locaux, sans accès réseau."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
errors = []
for page in root.rglob("*.md"):
    if {".git", "node_modules", "test-results", "playwright-report"}.intersection(page.relative_to(root).parts):
        continue
    for target in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target or "://" in target or target.startswith(("mailto:", "tel:")):
            continue
        path = (page.parent / unquote(target)).resolve()
        if not path.is_relative_to(root) or not path.exists():
            errors.append(f"{page.relative_to(root)} -> {target}")
if errors:
    print("Liens locaux introuvables :", *errors, sep="\n")
    sys.exit(1)
print("OK : liens Markdown locaux présents")
