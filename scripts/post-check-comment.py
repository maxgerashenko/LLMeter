#!/usr/bin/env python3
"""Post or update one sticky comment on a pull request from a check's Markdown summary.

  python3 scripts/post-check-comment.py <owner/repo> <pr-number> <summary.md>

The first line of the summary is a marker such as "<!-- release-check:SEO check -->";
a comment that already carries it is edited instead of adding a new one.
Needs GH_TOKEN. Failures are printed and ignored, so a read-only token (for example
on a fork) never fails the check itself.
"""
import json
import subprocess
import sys

repo, pr, path = sys.argv[1:4]
body = open(path, encoding="utf-8").read()
marker = body.splitlines()[0]


def gh(*args, data=None):
    return subprocess.run(["gh", "api", *args] + (["--input", "-"] if data else []),
                          input=data, capture_output=True, text=True)


try:
    found = None
    for page in range(1, 6):
        res = gh(f"repos/{repo}/issues/{pr}/comments?per_page=100&page={page}")
        if res.returncode:
            raise RuntimeError(res.stderr)
        items = json.loads(res.stdout)
        found = next((c for c in items if marker in (c.get("body") or "")), None)
        if found or len(items) < 100:
            break
    payload = json.dumps({"body": body})
    res = gh("-X", "PATCH", f"repos/{repo}/issues/comments/{found['id']}", data=payload) if found \
        else gh("-X", "POST", f"repos/{repo}/issues/{pr}/comments", data=payload)
    if res.returncode:
        raise RuntimeError(res.stderr)
except Exception as e:
    print(f"Could not post the comment (continuing): {e}")
