"""Turn a built site into a preview that works from any folder: relative paths, its own
title, kept out of search. Usage: make_preview.py SITE_DIR OUT_DIR"""
import re
import shutil
import sys
from pathlib import Path

site, out = Path(sys.argv[1]), Path(sys.argv[2])
shutil.copytree(site / "assets", out / "assets", dirs_exist_ok=True)
page = (site / "index.html").read_text(encoding="utf-8")
page = re.sub(r"<title>.*?</title>", '<title>Uptelier website preview</title>\n<meta name="claude:search" content="Preview of the website for Uptelier, an open-source app for watching and answering AI coding agents from a phone or computer. A product landing page with recordings, a list of file types, a comparison table, security notes and install steps, in warm brown, paper and blueprint blue.">', page, count=1, flags=re.S)
page = re.sub(r'(src|href|poster)="/(assets/|#)', r'\1="\2', page).replace('href="/"', 'href="#"')
page = re.sub(r'<link rel="canonical"[^>]*>', '<meta name="robots" content="noindex">', page)
(out / "index.html").write_text(page, encoding="utf-8")
