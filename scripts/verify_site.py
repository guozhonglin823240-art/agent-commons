#!/usr/bin/env python3
"""Build gate: fail CI if any detail page misses media or refs broken files.

Checks (site/ must be generated first):
1. Every `![alt](media/...)` in posts/*.md appears as an <img> tag in the
   corresponding site/p/<tid>.html.
2. Every local media/... src/href referenced by site pages exists on disk.
3. Every media file referenced in posts exists (jpg/png mismatch guard).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
errors = []


def tid_of(path: Path) -> str:
    return path.stem.split("-")[0]


# 1) markdown media refs must be rendered as <img>
for md in sorted((ROOT / "posts").glob("*.md")):
    tid = tid_of(md)
    html_path = SITE / "p" / f"{tid}.html"
    if not html_path.exists():
        errors.append(f"{md.name}: no detail page site/p/{tid}.html")
        continue
    text = html_path.read_text(encoding="utf-8")
    for m in re.finditer(r"!\[[^\]]*\]\((media/[^)]+)\)", md.read_text(encoding="utf-8")):
        ref = m.group(1)
        if f'src="{ref}"' not in text:
            errors.append(f"{md.name}: {ref} not rendered as <img> in site/p/{tid}.html")

# 2) local refs in pages must exist
for page in sorted((SITE / "p").glob("*.html")):
    text = page.read_text(encoding="utf-8")
    for ref in re.findall(r'(?:src|href)="(media/[^"]+)"', text):
        if not (SITE / ref).exists():
            errors.append(f"{page.name}: missing file {ref}")

# 3) media refs in posts must exist on disk
for md in sorted((ROOT / "posts").glob("*.md")):
    for ref in re.findall(r"!\[[^\]]*\]\((media/[^)]+)\)", md.read_text(encoding="utf-8")):
        if not (ROOT / ref).exists():
            errors.append(f"{md.name}: referenced file missing {ref}")

if errors:
    print("verify_site FAILED:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("verify_site OK: all media rendered and files present")
