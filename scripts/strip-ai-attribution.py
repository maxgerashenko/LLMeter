#!/usr/bin/env python3
"""Remove tool/AI attribution lines from a pull request's body and comments.

Uses the same patterns as check-no-ai-attribution.py so the two stay in sync.
Idempotent: only edits text that still contains a matching line, so a second
run changes nothing. Commit messages and branch names cannot be edited from
here; the check script still reports them.

Usage (CI):   strip-ai-attribution.py <owner/repo> <pr-number>
Usage (test): strip-ai-attribution.py --selftest
"""
import importlib.util, json, os, re, subprocess, sys

_spec = importlib.util.spec_from_file_location(
    "check", os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-no-ai-attribution.py"))
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)


def strip(text):
    """Return text without attribution lines (and any separator left dangling)."""
    if not text:
        return text
    lines = [l for l in text.splitlines()
             if not any(re.search(rx, l, re.I) for rx, _ in check.TEXT_PATTERNS)]
    out = "\n".join(lines).rstrip()
    out = re.sub(r"(\n\s*)*\n\s*(-{3,}|\*{3,})\s*$", "", out).rstrip()
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out.lstrip("\n")


def dirty(text):
    return bool(text) and strip(text) != text.rstrip()


def api(*args, stdin=None):
    return subprocess.run(["gh", "api", *args], check=True, capture_output=True, text=True, input=stdin).stdout


def selftest():
    bad = ("<!-- claude-projects-attribution: {} -->\n_Requested by **A** · [project thread](x)_\n\n"
           "Real text\n\n---\n🤖 Generated with [Claude Code](https://claude.com/claude-code)\n\n"
           "https://claude.ai/code/session_1\n")
    assert strip(bad) == "Real text", repr(strip(bad))
    assert strip(strip(bad)) == "Real text"
    assert not dirty("Claude Sonnet 5.5 scored 80\n")
    assert strip("Co-Authored-By: Claude <noreply@anthropic.com>") == ""
    print("selftest ok")


def main():
    if sys.argv[1:] == ["--selftest"]:
        return selftest()
    repo, num = sys.argv[1], sys.argv[2]
    pr = json.loads(api(f"repos/{repo}/pulls/{num}"))
    if dirty(pr["body"]):
        api("-X", "PATCH", f"repos/{repo}/pulls/{num}", "-f", f"body={strip(pr['body'])}")
        print("cleaned PR body")
    for kind in ("issues", "pulls"):
        for c in check.gh(f"repos/{repo}/{kind}/{num}/comments?per_page=100"):
            if not dirty(c["body"]):
                continue
            base = "issues" if kind == "issues" else "pulls"
            new = strip(c["body"])
            if new:
                api("-X", "PATCH", f"repos/{repo}/{base}/comments/{c['id']}", "-f", f"body={new}")
                print("cleaned comment", c["id"])
            else:
                api("-X", "DELETE", f"repos/{repo}/{base}/comments/{c['id']}")
                print("deleted empty comment", c["id"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
