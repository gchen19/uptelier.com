"""Check the built site: local files and anchors exist, captions and recordings match,
no template code is left. Usage: check_site.py SITE_DIR RELEASE_JSON"""
import json
import re
import sys
from pathlib import Path

site = Path(sys.argv[1])
release = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
pages = {str(p.relative_to(site)): p.read_text(encoding="utf-8") for p in sorted(site.rglob("*.html"))}
problems = []

version = release.get("version")
shown = re.findall(r'Latest release: <a id="release" href="([^"]+)">([^<]+)</a>', pages["index.html"])
if shown != ([(release["url"], version)] if version else []):
    problems.append(f"the page shows release {shown}, not {version}")
read = re.findall(r'"softwareVersion": "([^"]+)"', pages["index.html"])
if read != ([version] if version else []):
    problems.append(f"the structured data says version {read}, not {version}")

home_ids = re.findall(r'\bid="([^"]+)"', pages["index.html"])
sitemap = (site / "sitemap.xml").read_text(encoding="utf-8")
titles = [re.search(r"<title>(.*?)</title>", p, re.S)[1] for p in pages.values()]
problems += [f"title used twice: {t}" for t in sorted(set(titles)) if titles.count(t) > 1]

for name, page in pages.items():
    def bad(text):
        problems.append(f"{name}: {text}")

    if re.search(r"\{\{|\{%", page):
        bad("unrendered Liquid")
    if page.count("<h1") != 1:
        bad("needs exactly one h1")
    desc = re.search(r'<meta name="description" content="([^"]*)"', page)[1]
    if not 50 <= len(desc) <= 170:
        bad(f"description has {len(desc)} characters")
    canonical = re.search(r'<link rel="canonical" href="([^"]+)"', page)[1]
    if 'content="noindex"' not in page and f"<loc>{canonical}</loc>" not in sitemap:
        bad("not in the sitemap")

    ids = re.findall(r'\bid="([^"]+)"', page)
    for i in sorted(set(ids)):
        if ids.count(i) > 1:
            bad(f"id used twice: {i}")
    for a in re.findall(r'(?:href="#|aria-controls="|aria-labelledby=")([^"]+)"', page):
        if a not in ids:
            bad(f"no element for #{a}")
    for a in re.findall(r'href="/#([^"]+)"', page):
        if a not in home_ids:
            bad(f"no element for /#{a}")
    for v in re.findall(r'data-for="([^"]+)"', page):
        if f"v-{v}" not in ids:
            bad(f"captions for a missing recording: {v}")
    for ref in sorted(set(re.findall(r'(?:src|href|poster)="/([^"#]+)"', page))):
        if not (site / ref).exists():
            bad(f"missing file: /{ref}")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        json.loads(block)
for name in ("robots.txt", "sitemap.xml", "404.html", "CNAME", "assets/social-preview.png"):
    if not (site / name).exists():
        problems.append(f"missing {name}")

for p in problems:
    print(f"::error::{p}")
print(f"{len(problems)} problems")
sys.exit(bool(problems))
