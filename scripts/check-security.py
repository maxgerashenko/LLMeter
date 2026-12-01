#!/usr/bin/env python3
"""Security check for the production build (the release PR check named "Security check").

Scans the built site and the repository: secrets, page security meta, external
scripts, links, workflow permissions and the open items of articles/security-status.md.
GitHub Pages cannot set response headers, so header checks look at <meta> tags and
the rest is reported as a known open item (set headers in Cloudflare instead).

  ./scripts/build-prod.sh docs _prod local && python3 scripts/check-security.py _prod
"""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent))
from release_check_lib import Report, finish, load_pages, parse_args

KNOWN_OPEN = {
    "script-integrity-known": "Cytoscape on sources.html loads from jsDelivr without an integrity hash (add integrity and crossorigin, or serve it from assets/)",
    "csp-meta": "no Content-Security-Policy; GitHub Pages sends no headers, so use a <meta> tag or a Cloudflare rule",
    "referrer-meta": "no referrer policy",
    "actions-pinned": "actions are pinned to a version tag, not a commit SHA",
    "status-doc-open-items": "open items listed in articles/security-status.md",
}
# External scripts that cannot carry an integrity hash (they change) or are reviewed.
ALLOWED_NO_SRI = {"www.googletagmanager.com"}
# Reviewed script that still lacks an integrity hash: reported as a warning, not a failure.
KNOWN_NO_SRI = ("https://cdn.jsdelivr.net/npm/cytoscape@",)
SECRETS = {
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----",
    "AWS access key": r"\bAKIA[0-9A-Z]{16}\b",
    "GitHub token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b",
    "API key (sk-...)": r"\bsk-(?:ant-)?[A-Za-z0-9_-]{32,}\b",
    "Google API key": r"\bAIza[0-9A-Za-z_-]{35}\b",
    "Slack token": r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b",
    "Cloudflare token": r"(?i)cloudflare[^\n]{0,30}(?:token|key)[^\n]{0,10}[:=]\s*['\"]?[A-Za-z0-9_-]{37,}",
}


def tracked_files(repo):
    try:
        out = subprocess.run(["git", "-C", str(repo), "ls-files"], capture_output=True, text=True, check=True).stdout
        return [repo / f for f in out.splitlines()]
    except Exception:
        return [p for p in repo.rglob("*") if p.is_file() and ".git" not in p.parts]


def main():
    args = parse_args("Security check on the built site and repository")
    site, repo = Path(args.site), Path(args.repo)
    r = Report("Security check", KNOWN_OPEN)
    pages = load_pages(site)

    # Secrets in any tracked file
    hits = []
    for f in tracked_files(repo) + [p for p in site.rglob('*') if p.is_file()]:
        try:
            if f.stat().st_size > 3_000_000:
                continue
            t = f.read_text(errors="ignore")
        except Exception:
            continue
        for label, pat in SECRETS.items():
            if re.search(pat, t):
                hits.append(f"{f.name if site in f.parents else f.relative_to(repo)} ({label})")
    r.check("secrets", not hits, "no secrets or private keys found in tracked files" if not hits else "possible secret: " + "; ".join(hits[:10]))
    envs = [str(f.relative_to(repo)) for f in tracked_files(repo) if f.name.startswith(".env") or f.suffix in (".pem", ".p12", ".key")]
    r.check("secret-files", not envs, "no .env, .pem or key files tracked" if not envs else "tracked: " + ", ".join(envs))

    # Page meta
    csp = [n for n, p in pages.items() if n != "404.html" and not any((m.get("http-equiv") or "").lower() == "content-security-policy" for m in p.metas)]
    r.check("csp-meta", not csp, "every page has a Content-Security-Policy meta tag" if not csp else f"{len(csp)} pages have no Content-Security-Policy meta tag")
    ref = [n for n, p in pages.items() if n != "404.html" and not p.meta("name", "referrer")]
    r.check("referrer-meta", not ref, "every page sets a referrer policy" if not ref else f"{len(ref)} pages set no referrer policy")
    vp = [n for n, p in pages.items() if p.meta("name", "viewport") is None]
    r.check("viewport", not vp, "every page has a viewport meta", advice_only=True) if not vp else None

    # External scripts, mixed content, targets
    ext, known_ext, http, tgt = [], [], [], []
    for n, p in pages.items():
        for s in p.scripts:
            u = urlparse(s.get("src") or "")
            if u.netloc and not (s.get("integrity") and s.get("crossorigin") is not None) and u.netloc not in ALLOWED_NO_SRI:
                (known_ext if s["src"].startswith(KNOWN_NO_SRI) else ext).append(f"{n}: {s['src']}")
        for tag in p.scripts + p.links + p.imgs:
            v = tag.get("src") or tag.get("href") or ""
            if v.startswith("http://"):
                http.append(f"{n}: {v}")
        for a in p.anchors:
            if a.get("target") == "_blank" and "noopener" not in (a.get("rel") or ""):
                tgt.append(n)
    r.check("script-integrity", not ext, "every third-party script has an integrity hash (or is allow-listed)" if not ext else "third-party script without integrity and crossorigin: " + "; ".join(ext))
    r.check("script-integrity-known", not known_ext, "reviewed scripts have integrity hashes" if not known_ext else "reviewed script without integrity hash: " + "; ".join(known_ext))
    r.check("mixed-content", not http, "no http:// resources" if not http else "http:// resource: " + "; ".join(http[:10]))
    r.check("noopener", not tgt, "links with target=_blank use rel=noopener" if not tgt else f"target=_blank without rel=noopener on: {', '.join(sorted(set(tgt)))}", advice_only=True)
    inline = [n for n, p in pages.items() for s in p.scripts if not s.get("src") and s.get("type") != "application/ld+json"]
    r.check("inline-scripts", not inline, "no inline scripts", advice_only=True) if inline else None
    js = " ".join(f.read_text(errors="ignore") for f in site.glob("assets/*.js"))
    r.check("js-sinks", not re.search(r"\beval\(|new Function\(|document\.write\(", js), "no eval, new Function or document.write in site scripts")

    # Site files
    cname = site / "CNAME"
    r.check("cname", cname.exists() and cname.read_text().strip() == "llmeter.fyi", "CNAME is llmeter.fyi")
    r.check("nojekyll", (site / ".nojekyll").exists(), ".nojekyll is in the build")
    leaks = [p.name for p in site.rglob("*") if p.is_file() and p.name.startswith(".") and p.name not in (".nojekyll",)]
    r.check("dotfiles", not leaks, "no stray dotfiles in the build" if not leaks else "dotfiles published: " + ", ".join(leaks))

    # Workflow permissions
    wf = sorted((repo / ".github" / "workflows").glob("*.yml"))
    for f in wf:
        t = f.read_text()
        has_perm = re.search(r"^permissions:", t, re.M) or len(re.findall(r"^    permissions:", t, re.M)) >= len(re.findall(r"^  [a-z0-9_-]+:\n    (?:name|if|runs-on)", t, re.M))
        r.check(f"permissions:{f.name}", bool(has_perm), f"{f.name} sets explicit permissions")
        r.check(f"write-all:{f.name}", "write-all" not in t, f"{f.name} does not use write-all")
        if "pull_request_target" in t:
            risky = re.search(r"ref:\s*\$\{\{\s*github\.event\.pull_request\.head\.(?:sha|ref)", t)
            r.check(f"prt-checkout:{f.name}", not risky, f"{f.name} (pull_request_target) does not check out and run PR code" if not risky else f"{f.name} uses pull_request_target and checks out the PR head: PR code could run with write access")
    unpinned = sorted({f.name for f in wf for m in re.findall(r"uses:\s*([^\s#]+)", f.read_text()) if not re.search(r"@[0-9a-f]{40}$", m) and not m.startswith("./")})
    r.check("actions-pinned", not unpinned, "all actions are pinned to a commit SHA" if not unpinned else f"actions pinned by tag only in {len(unpinned)} workflows: " + ", ".join(unpinned))
    r.check("no-ai-attribution-workflow", (repo / ".github/workflows/no-ai-attribution.yml").exists(), "the 'No AI attribution' check is still in the repository")

    # Open items recorded in the status report
    sd = repo / "articles" / "security-status.md"
    if sd.exists():
        sec = sd.read_text().split("## Actions still open", 1)[-1].split("\n## ", 1)[0]
        items = [ln.split("|")[1].strip() for ln in sec.splitlines() if ln.startswith("|") and not ln.startswith("|---") and not ln.startswith("| Action")]
        r.check("status-doc-open-items", not items, "articles/security-status.md has no open actions" if not items else f"{len(items)} open: " + "; ".join(items))
    else:
        r.check("status-doc", False, "articles/security-status.md is missing")
    finish(r, args)


main()
