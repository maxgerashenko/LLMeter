#!/usr/bin/env python3
"""SEO check for the production build (the release PR check named "SEO check").

Static checks on the built HTML in <site>: title, H1, description, canonical,
sitemap and robots, JSON-LD, data present in the markup, broken internal links,
and the page plan in articles/seo-keywords-by-page.md.

  ./scripts/build-prod.sh docs _prod local && python3 scripts/check-seo.py _prod
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urldefrag, urlparse

sys.path.insert(0, str(Path(__file__).parent))
from release_check_lib import SITE, Report, finish, load_pages, parse_args

# Known open items: they warn instead of failing. Remove an entry once it is fixed;
# the check then fails if it ever comes back. Keep the issue numbers up to date.
KNOWN_OPEN = {
    "data-in-html": "pages still say 'Loading data' in the HTML until the pre-render step lands (issue #111)",
    "keyword-plan-title": "keyword plan proposals (issues #112 and later) are not applied yet",
}


def main():
    args = parse_args("SEO check on the built site")
    site, repo = Path(args.site), Path(args.repo)
    r = Report("SEO check", KNOWN_OPEN)
    pages = load_pages(site)
    if not pages:
        r.check("build", False, f"no .html files in {site}")
        finish(r, args)

    indexable = {n: p for n, p in pages.items() if n != "404.html" and not p.redirect_only()}
    titles, descs, loading_pages = {}, {}, []
    for name, p in indexable.items():
        title = " ".join(p.title.split())
        r.check(f"title:{name}", bool(title) and len(title) <= 70, f"{name} title {len(title)} characters" + ("" if 0 < len(title) <= 70 else " (needs 1 to 70)"))
        titles.setdefault(title, []).append(name)
        h1 = [" ".join(t.split()) for t in p.h1 if t.strip()]
        r.check(f"h1:{name}", len(h1) == 1, f"{name} has {len(h1)} H1 (needs exactly 1)")
        d = (p.meta("name", "description") or "").strip()
        r.check(f"description:{name}", 50 <= len(d) <= 170, f"{name} description {len(d)} characters (needs 50 to 170)")
        descs.setdefault(d, []).append(name)
        want = SITE + "/" + ("" if name == "index.html" else name)
        canon = p.canonical()
        r.check(f"canonical:{name}", canon == want, f"{name} canonical is {canon!r}, expected {want!r}")
        robots = p.meta("name", "robots") or ""
        r.check(f"noindex:{name}", "noindex" not in robots.lower(), f"{name} is indexable")
        for key in ("og:title", "og:description", "og:image"):
            r.check(f"{key}:{name}", bool(p.meta("property", key)), f"{name} has {key}")
        # JSON-LD must parse
        for i, block in enumerate(p.jsonld):
            try:
                data = json.loads(block)
                ok = bool(data.get("@context")) if isinstance(data, dict) else True
                r.check(f"jsonld:{name}#{i}", ok, f"{name} JSON-LD block {i + 1} is valid JSON with @context")
            except Exception as e:
                r.check(f"jsonld:{name}#{i}", False, f"{name} JSON-LD block {i + 1} does not parse: {e}")
        # Data is in the HTML, not a loading placeholder
        if "Loading" in p.text():
            loading_pages.append(name)
    r.check("data-in-html", not loading_pages, "no page shows a 'Loading' placeholder in its HTML" if not loading_pages else f"{len(loading_pages)} pages show 'Loading' in the HTML: " + ", ".join(loading_pages))
    for kind, table in (("title", titles), ("description", descs)):
        dups = {k: v for k, v in table.items() if len(v) > 1}
        r.check(f"unique-{kind}", not dups, f"every page has its own {kind}" if not dups else f"duplicate {kind}: " + "; ".join(", ".join(v) for v in dups.values()))

    # sitemap and robots
    sm = site / "sitemap.xml"
    robots = site / "robots.txt"
    r.check("robots", robots.exists() and f"Sitemap: {SITE}/sitemap.xml" in robots.read_text(), "robots.txt exists and points to the sitemap")
    if sm.exists():
        locs = re.findall(r"<loc>([^<]+)</loc>", sm.read_text())
        listed = set()
        for loc in locs:
            path = urlparse(loc).path.lstrip("/") or "index.html"
            listed.add(path)
            r.check(f"sitemap-url:{path}", loc.startswith(SITE) and (site / path).exists(), f"sitemap entry {loc} points to a built file")
        missing = sorted(set(indexable) - listed - {"anthropic.html", "intelligence.html"})
        r.check("sitemap-complete", not missing, "every page is in the sitemap" if not missing else "not in sitemap: " + ", ".join(missing))
    else:
        r.check("sitemap", False, "sitemap.xml is missing")

    # internal links and assets
    broken = []
    for name, p in pages.items():
        refs = [a.get("href") for a in p.anchors] + [l.get("href") for l in p.links] + [s.get("src") for s in p.scripts] + [i.get("src") for i in p.imgs]
        for ref in refs:
            if not ref or ref.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
                continue
            u = urlparse(urldefrag(ref)[0])
            if u.scheme in ("http", "https"):
                if u.netloc != "llmeter.fyi":
                    continue
            elif u.scheme or u.netloc:
                continue
            path = u.path
            target = site / path.lstrip("/")
            if path in ("", "/", ".", "./") or target.is_dir():
                target = (site if path in ("", "/", ".", "./") else target) / "index.html"
            if not target.exists():
                broken.append(f"{name} -> {ref}")
    r.check("internal-links", not broken, "no broken internal links or assets" if not broken else f"{len(broken)} broken: " + "; ".join(broken[:15]))

    # compare with the keyword plan
    plan = repo / "articles" / "seo-keywords-by-page.md"
    if plan.exists():
        text = plan.read_text(encoding="utf-8")
        drift = []
        for sec in re.split(r"\n### ", text)[1:]:
            files = re.findall(r"`([a-z-]+\.html)`", sec.split("\n", 1)[0])
            title_now = re.search(r"\| Title now \| (.+?) \|", sec)
            prim = re.search(r"\| Primary keywords \| (.+?) \|", sec)
            for f in files[:1]:
                p = pages.get(f)
                if not p:
                    r.check(f"plan-page:{f}", False, f"{f} is in articles/seo-keywords-by-page.md but not in the build")
                    continue
                if title_now and " ".join(p.title.split()) != title_now.group(1).strip():
                    drift.append(f)
                if prim:
                    kws = [k.strip().lower() for k in prim.group(1).split(";")]
                    hay = (" ".join(p.title.split()) + " " + " ".join(p.h1) + " " + (p.meta("name", "description") or "")).lower()
                    hit = [k for k in kws if k and k in hay]
                    r.check(f"keyword:{f}", bool(hit), f"{f} uses a primary keyword ({hit[0]})" if hit else f"{f} title, H1 and description use none of: {'; '.join(kws)}", advice_only=True)
        r.check("keyword-plan-title", not drift, "page titles match 'Title now' in the keyword plan" if not drift else "title differs from 'Title now' in the keyword plan (update the plan or the page): " + ", ".join(drift))
    else:
        r.check("keyword-plan", False, "articles/seo-keywords-by-page.md not found", advice_only=True)
    finish(r, args)


main()
