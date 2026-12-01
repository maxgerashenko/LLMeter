#!/usr/bin/env python3
"""Legal check for the production build (the release PR check named "Legal check").

Not legal advice: it only checks the items recorded in articles/legal-status.md.
  - Open items (A-01 and others) are KNOWN_OPEN: they warn until fixed.
  - Decisions already made (D-02, D-07, D-08 and so on) must keep holding: a
    regression fails the check.
  - New trackers, forms or third-party images fail, because the review file says
    a new tracker, form or image needs a new legal review.

  ./scripts/build-prod.sh docs _prod local && python3 scripts/check-legal.py _prod
"""
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent))
from release_check_lib import Report, finish, load_pages, parse_args

# Open items from articles/legal-status.md. When one is fixed, delete it here.
KNOWN_OPEN = {
    "L-02-privacy-notice": "A-01: no privacy notice page or footer link yet",
    "L-01-consent": "A-01: analytics runs without a consent step or cookie notice",
    "L-03-disclaimer": "A-04: no site-wide 'not investment advice, no warranty' line",
    "L-06-non-affiliation": "A-04: no 'not affiliated with or endorsed by the companies named' line",
    "L-11-contact": "A-07: no owner or contact line for data and takedown requests",
    "L-07-licence": "A-06: no LICENSE file in the repository",
    "L-04-source-terms": "A-05: terms of use of data sources not recorded (articles/source-terms.md)",
}
# Trackers and third-party hosts already reviewed. A new one fails the check.
REVIEWED_HOSTS = {"fonts.googleapis.com", "fonts.gstatic.com", "www.googletagmanager.com",
                  "www.google-analytics.com", "cdn.jsdelivr.net"}
FINANCE_PAGES = ["economy.html", "finance.html", "ipo.html", "jobs.html"]


def main():
    args = parse_args("Legal check on the built site")
    site, repo = Path(args.site), Path(args.repo)
    r = Report("Legal check", KNOWN_OPEN)
    pages = load_pages(site)
    alltext = {n: p.text().lower() for n, p in pages.items()}
    content = [n for n, p in pages.items() if n != "404.html" and not p.redirect_only()]

    # Open items (warn until fixed, fail if a fix is later undone)
    r.check("L-02-privacy-notice", any("privacy" in (a.get("href") or "").lower() or "privacy" in (a.get("href") or "") for p in pages.values() for a in p.anchors)
            and (site / "privacy.html").exists(), "a privacy notice page exists and is linked")
    r.check("L-01-consent", any(w in t for t in alltext.values() for w in ("cookie notice", "accept analytics", "consent")), "analytics has a consent step or notice")
    r.check("L-03-disclaimer", all("not investment" in alltext.get(n, "") or "not financial" in alltext.get(n, "") for n in FINANCE_PAGES if n in pages), "finance pages say the content is not investment advice")
    r.check("L-06-non-affiliation", any("not affiliated" in t or "not endorsed" in t for t in alltext.values()), "the site says it is not affiliated with the companies named")
    r.check("L-11-contact", any("contact" in t and "@" in t for t in alltext.values()) or any("mailto:" in (a.get("href") or "") for p in pages.values() for a in p.anchors), "an owner contact is shown")
    r.check("L-07-licence", any((repo / n).exists() for n in ("LICENSE", "LICENSE.md", "LICENSE.txt")), "the repository has a licence file")
    r.check("L-04-source-terms", (repo / "articles" / "source-terms.md").exists(), "source terms are recorded")

    # Decisions that must keep holding
    foot = [n for n in content if "independent project" in alltext[n]]
    r.check("D-08-footer", len(foot) == len(content), "every page says LLMeter is an independent project" if len(foot) == len(content) else "page without the 'independent project' footer: " + ", ".join(sorted(set(content) - set(foot))))
    fit = alltext.get("fit.html", "")
    r.check("D-07-mit-credit", "mit" in fit and "inference calculator" in fit, "Model Fit credits the MIT-licensed LLM Inference Calculator")
    est = [n for n in FINANCE_PAGES if n in pages and "estimate" not in alltext[n]]
    r.check("D-08-estimates", not est, "finance pages label estimates" if not est else "no 'estimate' label on: " + ", ".join(est))
    an = site / "assets" / "analytics.js"
    js = an.read_text() if an.exists() else ""
    r.check("D-02-privacy-signals", "doNotTrack" in js and "globalPrivacyControl" in js and "llmeter-analytics-optout" in js,
            "analytics honours Do Not Track, Global Privacy Control and the opt-out flag")

    # New trackers, forms and images need a new review
    hosts, forms, imgs = set(), [], set()
    for n, p in pages.items():
        for tag in p.scripts + p.links + p.anchors[:0]:
            u = urlparse(tag.get("src") or tag.get("href") or "")
            if u.netloc and tag.get("rel") != "canonical" and (tag.get("src") or tag.get("rel") in ("stylesheet", "preconnect")):
                hosts.add(u.netloc)
        forms += [n for f in p.forms]
        for i in p.imgs:
            imgs.add(i.get("src") or "")
    for f in site.glob("assets/*.js"):
        hosts |= {urlparse(u).netloc for u in re.findall(r"https?://[^\s\"'`)]+", f.read_text(errors="replace")) if any(k in u for k in ("googletagmanager", "google-analytics", "facebook", "doubleclick", "hotjar", "clarity.ms", "segment", "mixpanel", "plausible", "posthog"))}
    new = sorted(hosts - REVIEWED_HOSTS)
    r.check("new-third-party-hosts", not new, "no new third-party scripts, styles or trackers" if not new else "new third-party host (needs a legal review, see 'When to review again'): " + ", ".join(new))
    r.check("new-forms", not forms, "no forms collect data" if not forms else "form added on: " + ", ".join(sorted(set(forms))))
    bad = sorted(i for i in imgs if i and not i.split("?")[0].endswith("assets/og.png"))
    r.check("new-images", not bad, "no third-party logos or images" if not bad else "image added (check logo and trademark use): " + ", ".join(bad[:10]))
    logos = [p.name for p in site.glob("**/*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp") and p.name != "og.png"]
    r.check("new-image-files", not logos, "only the project's own og.png is shipped" if not logos else "image files added: " + ", ".join(logos[:10]))

    # Records
    r.check("D-04-attribution-rule", "No tool attribution" in (repo / "AGENTS.md").read_text() and (repo / ".github/workflows/no-ai-attribution.yml").exists(), "attribution rule and its check are in place")
    r.check("resources-file", (repo / "RESOURCES.md").exists(), "RESOURCES.md lists the public sources")
    ls = repo / "articles" / "legal-status.md"
    if ls.exists():
        m = re.search(r"Next review:\*\*\s*(\d{4}-\d{2}-\d{2})", ls.read_text())
        if m:
            due = date.fromisoformat(m.group(1))
            r.check("review-due", date.today() <= due, f"the legal review is due {due}", advice_only=True)
    else:
        r.check("legal-status", False, "articles/legal-status.md is missing")
    finish(r, args)


main()
