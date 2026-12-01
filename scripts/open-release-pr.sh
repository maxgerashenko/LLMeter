#!/usr/bin/env bash
# Open the production release pull request: main -> release.
#   usage: scripts/open-release-pr.sh
# Run it yourself (not from a workflow) so the SEO, Legal and Security checks start:
# pull requests opened by a workflow token do not trigger other workflows.
# Needs the GitHub CLI (gh) signed in.
set -euo pipefail
repo=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
git fetch -q origin main release
n=$(git rev-list --count origin/release..origin/main)
if [ "$n" = 0 ]; then echo "main has nothing new compared with release."; exit 0; fi
changes=$(git log --format='- %s' --first-parent origin/release..origin/main | head -40)
existing=$(gh pr list --base release --head main --state open --json number --jq '.[0].number // empty')
if [ -n "$existing" ]; then echo "A release PR is already open: #$existing"; exit 0; fi
url=$(gh pr create --base release --head main --title "Release to production $(date +%Y-%m-%d)" --body "Release candidate.

Changes since the last release:
$changes")
num=${url##*/}
gh pr edit "$num" --body "Release candidate. Merge to publish to https://llmeter.fyi (merge with a merge commit, not squash).

**Live preview of this release:** https://llmeter.fyi/pr/$num/

The SEO check, Legal check and Security check run on this pull request. Rollback: see RELEASING.md.

Changes since the last release:
$changes"
echo "$url"
