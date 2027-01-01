# uptelier.com

Source for www.uptelier.com, the website for [Uptelier](https://github.com/gchen19/uptelier).
It's a Jekyll site for GitHub Pages, set up like [silkrein.com](https://github.com/gchen19/silkrein.com).

## Change something

Edit on github.com or in an editor and push to `main`. The site rebuilds in a minute or two.

| To change | Edit |
|---|---|
| Page text, the comparison, the install steps | `index.html`; the Windows steps are in `_includes/install-windows.html` |
| The recordings' titles and captions | `_data/demos.yml` |
| The list of file types | `_data/formats.yml` |
| A guide page, its title and description for search | its file in `_guides/` |
| The home page's description for search | `description` in `_config.yml` |
| Colors and layout | `assets/site.css` |
| Header, page title, social preview | `_layouts/default.html` |
| Footer | `_includes/footer.html` |

The logo files, the tab icon and `social-preview.png` are unchanged copies from `brand/`
in the Uptelier repo.

## Keep it right when Uptelier changes

These are copied by hand from the Uptelier repo, so look at them when it changes:

- install steps: `README.md`, `docs/setup.md`, `docs/windows.md`
- the comparison, dated December 2026: `README.md`
- "Good to know before you install": `docs/limitations.md`
- file types: `docs/files.md`
- the guides in `_guides/`: the docs above, and Claude Code's page on Remote Control. Change `checked` and
  `last_modified_at` at the top when you have gone through one; the sitemap shows that date.

After new demo recordings, run `scripts/make_demos.sh ../uptelier`. It cuts the phone
and computer screens out of `docs/demos/`. Then check the caption times in `_data/demos.yml`.

## New Uptelier releases

The "Latest release" line follows Uptelier's GitHub releases by itself, in two ways. Drafts and
pre-releases are left out of both.

- `assets/site.js` asks GitHub when the page opens, so visitors see a new release at once.
- `.github/workflows/follow-release.yml` puts it into the page itself, which search engines read. It
  commits the release to `_data/release.json` and starts the build; without a new one, nothing is
  built. It is set to look every 15 minutes, but GitHub often starts such checks hours late. To have
  it at once: Actions, **Follow Uptelier releases**, **Run workflow**.

GitHub switches such schedules off in a repo with no activity for 60 days. So after 45 quiet days
the check makes a commit of its own.

## Preview locally

```sh
gem install jekyll -v 3.10.0 && gem install jekyll-sitemap kramdown-parser-gfm webrick
jekyll serve
```

## Hosting

- Repo settings, Pages: source **GitHub Actions**, custom domain `www.uptelier.com`, **Enforce HTTPS**.
- DNS: `www` is a CNAME to `gchen19.github.io`; the bare `uptelier.com` has A records to
  185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153.
- Search: `robots.txt` lets in every crawler, AI assistants' included, and `/sitemap.xml` lists all
  pages. Add the domain in Google Search Console and Bing Webmaster Tools once, and submit the
  sitemap. There is no `llms.txt`: Google says that it ignores such files.
