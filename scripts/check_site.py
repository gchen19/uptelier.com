"""Check the built site: local files and anchors exist, captions and recordings match,
no template code is left. Usage: check_site.py SITE_DIR RELEASE_JSON"""
import json
import re
import sys
from pathlib import Path

site = Path(sys.argv[1])
release = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
page = (site / "index.html").read_text(encoding="utf-8")
problems = []

if re.search(r"\{\{|\{%", page):
    problems.append("unrendered Liquid")
if release.get("version") and f">{release['version']}</a>" not in page:
    problems.append(f"the page does not show release {release['version']}")

ids = re.findall(r'\bid="([^"]+)"', page)
problems += [f"id used twice: {i}" for i in sorted(set(ids)) if ids.count(i) > 1]
problems += [f"no element for #{a}" for a in re.findall(r'(?:href="/?#|aria-controls="|aria-labelledby=")([^"]+)"', page) if a not in ids]
problems += [f"captions for a missing recording: {v}" for v in re.findall(r'data-for="([^"]+)"', page) if f"v-{v}" not in ids]
for ref in sorted(set(re.findall(r'(?:src|href|poster)="/([^"#]+)"', page))):
    if not (site / ref).exists():
        problems.append(f"missing file: /{ref}")
for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
    json.loads(block)
for name in ("robots.txt", "sitemap.xml", "404.html", "CNAME", "assets/social-preview.png"):
    if not (site / name).exists():
        problems.append(f"missing {name}")

for p in problems:
    print(f"::error::{p}")
print(f"{len(problems)} problems")
sys.exit(bool(problems))
