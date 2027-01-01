"""Turn a built site into a preview that works from any folder: relative paths, kept out
of search. Usage: make_preview.py SITE_DIR OUT_DIR"""
import re
import shutil
import sys
from pathlib import Path

site, out = Path(sys.argv[1]), Path(sys.argv[2])
shutil.copytree(site / "assets", out / "assets", dirs_exist_ok=True)
about = ('<meta name="claude:search" content="Preview of the website for Uptelier, an open-source app for watching '
         'and answering AI coding agents from a phone or computer: a landing page and guides, with recordings, file '
         'types, comparisons and install steps, in warm brown, paper and blueprint blue.">')
for src in sorted(site.rglob("index.html")):
    name = src.relative_to(site)
    up = "../" * (len(name.parts) - 1)

    def link(m):
        path, hash_ = m[2], m[3] or ""
        if path and not path.endswith("/"):  # a file
            return f'{m[1]}="{up}{path}{hash_}"'
        return f'{m[1]}="{up}{path}index.html{hash_}"'

    page = src.read_text(encoding="utf-8")
    page = re.sub(r'\b(src|href|poster)="/([^"#]*)(#[^"]*)?"', link, page)
    page = page.replace("</title>", f" (preview)</title>\n{about}", 1)
    page = re.sub(r'<link rel="canonical"[^>]*>', '<meta name="robots" content="noindex">', page)
    (out / name).parent.mkdir(parents=True, exist_ok=True)
    (out / name).write_text(page, encoding="utf-8")
