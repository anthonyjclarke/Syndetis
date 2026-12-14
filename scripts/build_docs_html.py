#!/usr/bin/env python3
"""Build one self-contained HTML file from every Markdown document in the repo.

Usage, from the repository root:

    python3 scripts/build_docs_html.py

Writes docs/Syndetis-documentation.html. Images are embedded, links between
documents become in-page links, and links to other repository files point at
GitHub. Needs the markdown-it-py package (pip install markdown-it-py).
"""

import base64
import html
import mimetypes
import posixpath
import re
import subprocess
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs" / "Syndetis-documentation.html"
REPO_URL = "https://github.com/anthonyjclarke/Syndetis/blob/dev/"

# Sidebar groups, in reading order. Anything not listed lands under "Other".
GROUPS = [
    ("Project", ["README.md", "CHANGELOG.md"]),
    ("Board and setup", ["docs/WT32-ETH01.md", "LINUX_SETUP.md", "RESTORE_USB.md"]),
    ("v0.7.0 release", ["docs/v0.7.0-release.md", "docs/v0.7.0-field-acceptance.md", "docs/PROFINET.md"]),
    ("Earlier releases", ["docs/RELEASE_MANIFEST.md", "docs/FINAL_FIELD_ACCEPTANCE.md",
                          "docs/FINAL_RELIABILITY_REPORT.md", "docs/VERIFICATION.md", "docs/SECURITY_REVIEW.md"]),
    ("Validation and housekeeping", ["VALIDATION.md", "MIGRATION_MANIFEST.md",
                                     "docs/EXTERNAL_BACKUP_CHECKLIST.md", "docs/REPOSITORY_CLEANUP.md"]),
    ("Milestone 6", ["docs/milestone6/README.md", "docs/milestone6/PLAN.md", "docs/milestone6/M6C_MIGRATION_PLAN.md",
                     "docs/milestone6/M6D_WIFI_OTA_0.5.1.md", "docs/milestone6/M6E_ETHERNET_OTA_0.5.2.md",
                     "docs/milestone6/HARDWARE_ACCEPTANCE.md", "docs/milestone6/HARDWARE_INSPECTION_RESULTS.md",
                     "docs/milestone6/RESULTS.md"]),
    ("Milestone 5C checkpoint", ["docs/checkpoints/milestone5c/README.md",
                                 "docs/checkpoints/milestone5c/PRESERVATION.md",
                                 "docs/checkpoints/milestone5c/MIGRATION_MANIFEST.md"]),
]

CSS = """
:root { --bg:#ffffff; --fg:#1f2328; --muted:#59636e; --line:#d1d9e0; --side:#f6f8fa; --link:#0969da; --code:#eff1f3; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#0d1117; --fg:#e6edf3; --muted:#9198a1; --line:#3d444d; --side:#151b23; --link:#4493f8; --code:#262c36; }
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 16px; }
body { margin:0; background:var(--bg); color:var(--fg); font:16px/1.6 -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; }
nav { position:fixed; top:0; left:0; bottom:0; width:300px; overflow-y:auto; background:var(--side);
      border-right:1px solid var(--line); padding:20px 16px 40px; font-size:14px; }
nav h1 { font-size:18px; margin:0 0 4px; }
nav p { margin:0 0 16px; color:var(--muted); font-size:12px; }
nav h2 { font-size:12px; text-transform:uppercase; letter-spacing:.05em; color:var(--muted); margin:18px 0 6px; }
nav a { display:block; padding:3px 8px; border-radius:6px; color:var(--fg); text-decoration:none; }
nav a:hover { background:var(--line); }
main { margin-left:300px; padding:24px 48px 80px; max-width:1080px; }
section.doc { padding-bottom:40px; margin-bottom:40px; border-bottom:3px solid var(--line); }
.path { font:12px ui-monospace, Menlo, monospace; color:var(--muted); margin:0 0 4px; }
h1, h2, h3, h4 { line-height:1.25; margin:1.6em 0 .6em; }
h1 { font-size:2em; margin-top:.2em; padding-bottom:.3em; border-bottom:1px solid var(--line); }
h2 { font-size:1.45em; padding-bottom:.3em; border-bottom:1px solid var(--line); }
a { color:var(--link); }
img { max-width:100%; height:auto; border-radius:6px; }
code { background:var(--code); padding:.15em .35em; border-radius:5px; font:85% ui-monospace, Menlo, monospace; }
pre { background:var(--code); padding:14px 16px; border-radius:8px; overflow-x:auto; }
pre code { background:none; padding:0; font-size:13px; }
.table { overflow-x:auto; margin:1em 0; }
table { border-collapse:collapse; }
th, td { border:1px solid var(--line); padding:6px 12px; vertical-align:top; }
th { background:var(--side); }
blockquote { margin:1em 0; padding:.2em 1em; border-left:4px solid var(--line); color:var(--muted); }
hr { border:0; border-top:1px solid var(--line); margin:2em 0; }
@media (max-width: 900px) {
  nav { position:static; width:auto; border-right:0; border-bottom:1px solid var(--line); }
  main { margin-left:0; padding:16px 18px 60px; }
}
@media print { nav { display:none; } main { margin:0; max-width:none; } section.doc { break-after:page; } }
"""


def doc_id(path):
    return "doc-" + re.sub(r"[^a-z0-9]+", "-", path.lower()).strip("-")


def github_slug(text):
    """Heading anchor the way GitHub builds it, so existing #links keep working."""
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def data_uri(file):
    mime = mimetypes.guess_type(file.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(file.read_bytes()).decode("ascii")


def render(path, docs, md):
    """Return (title, html) for one Markdown file, with ids, links and images fixed up."""
    this = doc_id(path)
    body = md.render((ROOT / path).read_text(encoding="utf-8"))
    seen = {}

    def heading(m):
        slug = github_slug(m.group(2))
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        if n:
            slug = f"{slug}-{n}"
        return f'<h{m.group(1)} id="{this}--{slug}">{m.group(2)}</h{m.group(1)}>'

    body = re.sub(r"<h([1-6])>(.*?)</h\1>", heading, body, flags=re.S)

    def resolve(target):
        return posixpath.normpath(posixpath.join(posixpath.dirname(path), target))

    def link(m):
        href = html.unescape(m.group(1))
        if re.match(r"[a-z][a-z0-9+.-]*:", href, re.I):
            return m.group(0)
        target, _, anchor = href.partition("#")
        if not target:
            return f'href="#{this}--{anchor}"'
        target = resolve(target)
        if target in docs:
            dest = doc_id(target) + (f"--{anchor}" if anchor else "")
            return f'href="#{dest}"'
        return f'href="{html.escape(REPO_URL + target + (f"#{anchor}" if anchor else ""))}"'

    def image(m):
        src = html.unescape(m.group(1))
        if re.match(r"[a-z][a-z0-9+.-]*:", src, re.I):
            return m.group(0)
        file = ROOT / resolve(src)
        return f'src="{data_uri(file)}"' if file.is_file() else m.group(0)

    body = re.sub(r'href="([^"]*)"', link, body)
    body = re.sub(r'src="([^"]*)"', image, body)
    body = body.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")

    title = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    title = re.sub(r"<[^>]+>", "", title.group(1)).strip() if title else path
    return title, body


def main():
    tracked = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True)
    docs = [p for p in tracked.stdout.splitlines() if (ROOT / p).is_file()]
    listed = {p for _, paths in GROUPS for p in paths}
    groups = [(name, [p for p in paths if p in docs]) for name, paths in GROUPS]
    other = sorted(p for p in docs if p not in listed)
    if other:
        groups.append(("Other", other))

    md = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
    nav, sections = [], []
    for name, paths in groups:
        if not paths:
            continue
        nav.append(f"<h2>{html.escape(name)}</h2>")
        for path in paths:
            title, body = render(path, set(docs), md)
            nav.append(f'<a href="#{doc_id(path)}" title="{html.escape(path)}">{html.escape(title)}</a>')
            sections.append(f'<section class="doc" id="{doc_id(path)}">\n<p class="path">{html.escape(path)}</p>\n{body}</section>')

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Syndetis documentation</title>
<style>{CSS}</style>
</head>
<body>
<nav>
<h1>Syndetis</h1>
<p>All project documentation in one page, built from the Markdown files by <code>scripts/build_docs_html.py</code>.</p>
{chr(10).join(nav)}
</nav>
<main>
{chr(10).join(sections)}
</main>
</body>
</html>
"""
    OUTPUT.write_text(page, encoding="utf-8")
    print(f"{OUTPUT.relative_to(ROOT)}: {len(sections)} documents, {OUTPUT.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
