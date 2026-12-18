#!/usr/bin/env python3
"""
compare_builds.py - compare two Hugo builds of the site before merging or deploying

Answers: did any URL disappear, what moved, what changed on each page, and is
any image, script or link to a local file broken in the new build?

Python 3 standard library only. Reads the two build folders; the only thing it
writes is the optional --report file.

Building two branches into separate folders
-------------------------------------------
Use hugo's --destination flag (https://gohugo.io/commands/hugo/) with folders
OUTSIDE the repo, so public/ and git status are left alone:

  git switch main
  hugo --minify --destination ../builds/old
  git switch version2
  hugo --minify --destination ../builds/new

Build both with the same Hugo version on the same day. Future-dated pages and
date-driven widgets otherwise differ for reasons unrelated to your change. Add
-F to both builds to include future-dated pages. Use empty destination folders:
Hugo does not delete files left there by an earlier build.

Usage
-----
  python3 scripts/compare_builds.py OLD_BUILD_DIR NEW_BUILD_DIR
  python3 scripts/compare_builds.py OLD NEW --report ../builds/report.md
  python3 scripts/compare_builds.py OLD NEW --sample 20
  python3 scripts/compare_builds.py OLD NEW --strict

  --report PATH   write the full Markdown report to PATH
  --sample N      show at most N rows per list on screen (default 10; 0 = all).
                  The report file always has every row. Missing URLs are
                  always listed in full.
  --strict        also fail if the new build has any broken local reference,
                  including ones the old build already had. Absent /pagefind/
                  files do not count.
  --site URL      the site's own address (default https://nbasastro.org)

Exit codes
----------
  0  every old URL still exists, as a page or as a redirect to an existing page
  1  at least one old URL is missing from the new build; with --strict, also
     if any local reference in the new build is broken
  2  bad arguments, or a folder that does not look like a build

Without --strict, broken references are reported but do not change the exit
code, so read that section of the report too. Page changes never change it.

Reading the report
------------------
  Missing URLs       Old addresses that would now be a 404. Restore the page,
                     or add its old address to "aliases" in front matter.
  Now redirects      Old pages that are now Hugo alias stubs, with their
                     targets. Expected when pages move. A redirect whose target
                     does not exist counts as missing.
  Added URLs         Pages that are new. A moved page appears here and under
                     "Now redirects".
  Broken references  Local files that a page in the new build names but that do
                     not exist. "new" means the old build did not have the same
                     broken reference.
  Page changes       Pages in both builds whose title, h1 count, img count or
                     HTML size differ. Small size changes are normal: the
                     header banner is picked at random on every build.

Not checked: ordinary <a href> links, files loaded by JavaScript or named only
inside CSS, and anything on another domain. /pagefind/ files are listed
separately, because they are created after Hugo by "npx pagefind".
"""

import argparse
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

DEFAULT_SITE = "https://nbasastro.org"
IMAGE_EXT = re.compile(r"\.(jpe?g|png|webp|gif|svg|avif|ico|bmp)$", re.I)
REFRESH_URL = re.compile(r"url\s*=\s*['\"]?([^'\"]+)", re.I)


class PageParser(HTMLParser):
    """Collect the title, h1/img counts, local references and any redirect."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None
        self.h1 = 0
        self.img = 0
        self.refs = []  # (kind, url)
        self.redirect = None
        self._capture = None
        self._buffer = []
        self._svg_depth = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "svg":
            self._svg_depth += 1
        elif tag == "title" and self.title is None and not self._svg_depth:
            self._capture, self._buffer = "title", []
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img":
            self.img += 1
            if a.get("src"):
                self.refs.append(("img src", a["src"]))
        elif tag == "script":
            if a.get("src"):
                self.refs.append(("script src", a["src"]))
            if a.get("type", "").lower() == "application/ld+json":
                self._capture, self._buffer = "jsonld", []
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if a.get("href") and not {"canonical", "alternate"} & set(rel):
                self.refs.append(("link href", a["href"]))
        elif tag == "meta":
            if a.get("http-equiv", "").lower() == "refresh":
                m = REFRESH_URL.search(a.get("content", ""))
                if m:
                    self.redirect = m.group(1).strip()
            if a.get("property", "").lower() == "og:image" and a.get("content"):
                self.refs.append(("og:image", a["content"]))
        if tag in ("img", "source") and a.get("srcset"):
            for candidate in re.split(r",\s+", a["srcset"].strip()):
                if candidate.split():
                    self.refs.append(("srcset", candidate.split()[0]))

    def handle_endtag(self, tag):
        if tag == "svg":
            self._svg_depth = max(0, self._svg_depth - 1)
        elif tag == "title" and self._capture == "title":
            self.title = " ".join("".join(self._buffer).split())
            self._capture = None
        elif tag == "script" and self._capture == "jsonld":
            self._read_jsonld("".join(self._buffer))
            self._capture = None

    def handle_data(self, data):
        if self._capture:
            self._buffer.append(data)

    def _read_jsonld(self, text):
        try:
            data = json.loads(text)
        except ValueError:
            self.refs.append(("JSON-LD", None))  # reported as unreadable
            return
        stack = [data]
        while stack:
            item = stack.pop()
            if isinstance(item, dict):
                stack.extend(item.values())
            elif isinstance(item, list):
                stack.extend(item)
            elif isinstance(item, str) and "://" in item and " " not in item:
                if IMAGE_EXT.search(urlsplit(item).path):
                    self.refs.append(("JSON-LD image", item))


def url_for(rel):
    """index.html -> /, foo/index.html -> /foo/, 404.html -> /404.html"""
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def local_path(url, page_url, site_host):
    """Decoded site path for a reference, or None if it is not a local file."""
    if not url or url.startswith(("#", "data:", "blob:", "javascript:", "mailto:")):
        return None
    parts = urlsplit(urljoin(f"https://{site_host}{page_url}", url.strip()))
    if parts.scheme not in ("http", "https") or parts.netloc.lower() != site_host:
        return None
    return unquote(parts.path) or "/"


def exists(root, path):
    """True if the build serves this path, as a file or as a folder's index."""
    target = os.path.join(root, path.lstrip("/"))
    if path.endswith("/"):
        return os.path.isfile(os.path.join(target, "index.html"))
    return os.path.isfile(target) or os.path.isfile(os.path.join(target, "index.html"))


def scan_page(job):
    root, rel, site_host = job
    path = os.path.join(root, rel)
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    parser = PageParser()
    parser.feed(text)
    parser.close()
    page_url = url_for(rel)
    broken = []
    if parser.redirect is None:
        for kind, url in sorted(set(parser.refs), key=str):
            if url is None:
                broken.append((kind, "(could not be read as JSON)"))
                continue
            p = local_path(url, page_url, site_host)
            if p is not None and not exists(root, p):
                broken.append((kind, p))
    return page_url, {
        "title": parser.title or "",
        "h1": parser.h1,
        "img": parser.img,
        "size": os.path.getsize(path),
        "redirect": parser.redirect,
        "broken": broken,
    }


def scan_build(root, site_host, pool):
    rels = []
    for folder, _, names in os.walk(root):
        for name in names:
            if name.lower().endswith(".html"):
                rels.append(Path(folder, name).relative_to(root).as_posix())
    jobs = [(str(root), rel, site_host) for rel in sorted(rels)]
    return dict(pool.map(scan_page, jobs, chunksize=25))


def redirect_problem(url, pages, root, site_host):
    """None if the redirect ends at something that exists, else the reason."""
    seen = set()
    while True:
        if url in seen:
            return "redirect loop"
        seen.add(url)
        target = pages[url]["redirect"]
        p = local_path(target, url, site_host)
        if p is None:
            return None  # another site: cannot be checked here
        if not exists(root, p):
            return f"redirects to {p}, which does not exist"
        key = p if p in pages else p.rstrip("/") + "/"
        if key not in pages or pages[key]["redirect"] is None:
            return None
        url = key


def compare(old, new, new_root, site_host):
    result = {"missing": [], "redirects": [], "added": [], "changes": [], "broken": []}
    for url, page in sorted(old.items()):
        if url not in new:
            result["missing"].append((url, "no page or redirect"))
            continue
        target = new[url]["redirect"]
        if target is not None:
            problem = redirect_problem(url, new, new_root, site_host)
            if problem:
                result["missing"].append((url, problem))
            elif page["redirect"] is None:
                shown = local_path(target, url, site_host) or target
                result["redirects"].append((url, shown))
            continue
        diffs = [
            (key, page[key], new[url][key])
            for key in ("title", "h1", "img", "size")
            if page["redirect"] is None and page[key] != new[url][key]
        ]
        if diffs:
            result["changes"].append((url, diffs))
    result["added"] = [
        (u, "redirect" if new[u]["redirect"] else "page") for u in sorted(set(new) - set(old))
    ]
    old_broken = {(u, k, p) for u, page in old.items() for k, p in page["broken"]}
    grouped = {}
    for url, page in new.items():
        for kind, path in page["broken"]:
            item = grouped.setdefault((path, kind), {"pages": [], "new": False})
            item["pages"].append(url)
            item["new"] |= (url, kind, path) not in old_broken
    for (path, kind), item in sorted(grouped.items()):
        result["broken"].append((path, kind, sorted(item["pages"]), item["new"]))
    return result


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def table(headers, rows, limit):
    if not rows:
        return ["None.", ""]
    shown = rows if not limit else rows[:limit]
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(cell(c) for c in row) + " |" for row in shown]
    if len(shown) < len(rows):
        out.append(f"\n...and {len(rows) - len(shown)} more.")
    return out + [""]


def split_pagefind(broken):
    """(real broken references, absent /pagefind/ files)"""
    pagefind = [b for b in broken if b[0].startswith("/pagefind/")]
    return [b for b in broken if b not in pagefind], pagefind


def has_failed(r, strict):
    return bool(r["missing"] or (strict and split_pagefind(r["broken"])[0]))


def render(old_dir, new_dir, old, new, r, limit, strict):
    pages = lambda b: sum(p["redirect"] is None for p in b.values())
    broken, pagefind = split_pagefind(r["broken"])
    notable = [c for c in r["changes"] if any(k != "size" for k, _, _ in c[1])]
    size_only = [c for c in r["changes"] if all(k == "size" for k, _, _ in c[1])]
    size_only.sort(key=lambda c: -abs(c[1][0][2] - c[1][0][1]))
    out = [
        "# Build comparison",
        "",
        f"**Result: {'FAIL' if has_failed(r, strict) else 'PASS'}**{' (strict)' if strict else ''} - "
        f"{len(r['missing'])} old URL(s) missing, {len(broken)} broken local reference(s)",
        "",
        f"- Old: `{old_dir}`: {pages(old)} pages, {len(old) - pages(old)} redirects",
        f"- New: `{new_dir}`: {pages(new)} pages, {len(new) - pages(new)} redirects",
        "",
        f"## Missing URLs ({len(r['missing'])})",
        "",
    ]
    out += table(["Old URL", "Problem"], r["missing"], 0)
    out += [f"## Now redirects ({len(r['redirects'])})", ""]
    out += table(["Old URL", "Redirects to"], r["redirects"], limit)
    out += [f"## Added URLs ({len(r['added'])})", ""]
    out += table(["URL", "Kind"], r["added"], limit)
    out += [f"## Broken references in the new build ({len(broken)})", ""]
    out += table(
        ["File", "Named by", "Pages", "First page", "Status"],
        [(p, k, len(u), u[0], "new" if n else "already broken") for p, k, u, n in broken],
        limit,
    )
    if pagefind:
        out += [
            f"{len(pagefind)} `/pagefind/` file(s) are also absent. That is expected "
            "unless `npx pagefind --site BUILD_DIR` was run on this build.",
            "",
        ]
    out += [f"## Page changes: title, h1 or img ({len(notable)})", ""]
    out += table(
        ["URL", "Change"],
        [(u, "; ".join(f"{k}: {a} -> {b}" for k, a, b in d)) for u, d in notable],
        limit,
    )
    out += [f"## Page changes: HTML size only ({len(size_only)})", ""]
    out += table(
        ["URL", "Old bytes", "New bytes", "Difference"],
        [(u, d[0][1], d[0][2], f"{d[0][2] - d[0][1]:+d}") for u, d in size_only],
        limit,
    )
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(
        description="Compare two Hugo builds: missing URLs, redirects, page changes, broken references."
    )
    ap.add_argument("old", type=Path, metavar="OLD_BUILD_DIR")
    ap.add_argument("new", type=Path, metavar="NEW_BUILD_DIR")
    ap.add_argument("--report", type=Path, help="write the full Markdown report here")
    ap.add_argument("--sample", type=int, default=10, metavar="N",
                    help="rows per list on screen (default 10; 0 = all)")
    ap.add_argument("--strict", action="store_true",
                    help="also fail if the new build has broken local references")
    ap.add_argument("--site", default=DEFAULT_SITE, help=f"site address (default {DEFAULT_SITE})")
    args = ap.parse_args()
    if args.sample < 0:
        ap.error("--sample must be 0 or more")
    for folder in (args.old, args.new):
        if not (folder / "index.html").is_file():
            ap.error(f"not a site build (no index.html): {folder}")
    site_host = urlsplit(args.site).netloc.lower()
    if not site_host:
        ap.error("--site must be a full address such as https://nbasastro.org")

    with ProcessPoolExecutor(max_workers=min(6, os.cpu_count() or 1)) as pool:
        old = scan_build(args.old, site_host, pool)
        new = scan_build(args.new, site_host, pool)
    result = compare(old, new, str(args.new), site_host)

    print(render(args.old, args.new, old, new, result, args.sample, args.strict))
    if args.report:
        args.report.write_text(
            render(args.old, args.new, old, new, result, 0, args.strict) + "\n", encoding="utf-8"
        )
        print(f"Full report: {args.report}")
    return 1 if has_failed(result, args.strict) else 0


if __name__ == "__main__":
    sys.exit(main())
