"""Shared helpers for the three release checks (SEO, Legal, Security).

Each check script collects results with Report.check(...) and prints a Markdown
summary. Result levels:
  PASS  the item is fine
  WARN  the item is a known open item (listed in the script's KNOWN_OPEN) or advice
  FAIL  a regression or a new problem: the check exits 1

Run locally, for example:
  ./scripts/build-prod.sh docs _prod local && python3 scripts/check-seo.py _prod
Add --strict to turn every warning into a failure.
"""
import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SITE = "https://llmeter.fyi"
ICON = {"PASS": "✅", "WARN": "⚠️", "FAIL": "❌"}


class Report:
    def __init__(self, title, known_open=None):
        self.title = title
        self.known_open = known_open or {}
        self.rows = []  # (id, level, text)

    def check(self, cid, ok, text, advice_only=False):
        """ok True -> PASS. ok False -> WARN if cid is a known open item (or advice), else FAIL."""
        if ok:
            level = "PASS"
            if cid in self.known_open:
                text += f" (fixed: remove {cid} from KNOWN_OPEN)"
        elif cid in self.known_open or advice_only:
            level = "WARN"
            if cid in self.known_open:
                text += f" (known open: {self.known_open[cid]})"
        else:
            level = "FAIL"
        self.rows.append((cid, level, text))

    def counts(self):
        c = {"PASS": 0, "WARN": 0, "FAIL": 0}
        for _, level, _ in self.rows:
            c[level] += 1
        return c

    def failed(self, strict=False):
        c = self.counts()
        return c["FAIL"] > 0 or (strict and c["WARN"] > 0)

    def markdown(self, strict=False):
        c = self.counts()
        verdict = "failed" if self.failed(strict) else ("passed with warnings" if c["WARN"] else "passed")
        out = [f"<!-- release-check:{self.title} -->",
               f"### {self.title}: {verdict}",
               f"{c['PASS']} passed, {c['WARN']} warnings, {c['FAIL']} failed.", ""]
        for level in ("FAIL", "WARN"):
            rows = [r for r in self.rows if r[1] == level]
            if rows:
                out.append(f"**{'Failures' if level == 'FAIL' else 'Warnings'}**")
                out += [f"- {ICON[level]} `{cid}` {text}" for cid, _, text in rows]
                out.append("")
        passed = [r for r in self.rows if r[1] == "PASS"]
        if passed:
            out.append(f"<details><summary>{len(passed)} passed</summary>\n")
            out += [f"- {ICON['PASS']} `{cid}` {text}" for cid, _, text in passed]
            out.append("\n</details>")
        return "\n".join(out) + "\n"


def parse_args(description):
    ap = argparse.ArgumentParser(description=description)
    ap.add_argument("site", nargs="?", default="_prod", help="built site folder (output of scripts/build-prod.sh)")
    ap.add_argument("--repo", default=".", help="repository root (default: current folder)")
    ap.add_argument("--strict", action="store_true", help="fail on warnings too")
    ap.add_argument("--summary", help="also write the Markdown summary to this file")
    return ap.parse_args()


def finish(report, args):
    md = report.markdown(args.strict)
    print(md)
    if args.summary:
        Path(args.summary).write_text(md, encoding="utf-8")
    sys.exit(1 if report.failed(args.strict) else 0)


class Page(HTMLParser):
    """Collects the parts of a page the checks care about."""

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.h1 = []
        self.metas = []       # attribute dicts
        self.links = []       # attribute dicts of <link>
        self.scripts = []     # attribute dicts of <script>
        self.jsonld = []
        self.anchors = []     # attribute dicts of <a>
        self.imgs = []
        self.forms = []
        self.body_text = []
        self._stack = []
        self._cur_script = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self._stack.append(tag)
        if tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag == "script":
            self.scripts.append(a)
            self._cur_script = a if a.get("type") == "application/ld+json" else None
            if self._cur_script is not None:
                self.jsonld.append("")
        elif tag == "a":
            self.anchors.append(a)
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "form":
            self.forms.append(a)
        if tag == "h1":
            self.h1.append("")

    def handle_endtag(self, tag):
        if tag == "script":
            self._cur_script = None
        while self._stack and self._stack.pop() != tag:
            pass

    def handle_data(self, data):
        cur = self._stack[-1] if self._stack else ""
        if cur == "title":
            # Only the page title: SVG <title> tooltips in the body (charts) are not it.
            if "head" in self._stack:
                self.title += data
        elif cur == "script":
            if self._cur_script is not None:
                self.jsonld[-1] += data
        elif cur != "style":
            self.body_text.append(data)
            if "h1" in self._stack and self.h1:
                self.h1[-1] += data

    def meta(self, key, value):
        for m in self.metas:
            if m.get(key) == value:
                return m.get("content", "")
        return None

    def canonical(self):
        for l in self.links:
            if l.get("rel") == "canonical":
                return l.get("href")
        return None

    def text(self):
        return " ".join(" ".join(self.body_text).split())

    def redirect_only(self):
        return any((m.get("http-equiv") or "").lower() == "refresh" for m in self.metas)


def load_pages(site):
    pages = {}
    for p in sorted(Path(site).glob("*.html")):
        pages[p.name] = Page(p.read_text(encoding="utf-8", errors="replace"))
    return pages
