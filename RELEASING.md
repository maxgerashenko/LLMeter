# Releasing to production

In plain words: **main is the dev version, `release` is what goes live.** Many changes can land on main with only light checks. Production changes only when you merge a release pull request, and that pull request runs three separate checks: SEO, Legal and Security.

```
feature branch --PR--> main (dev)  --release PR--> release --publish--> pages-prod --> llmeter.fyi
   light checks only              SEO / Legal / Security checks
```

## One-time setup (Max)

1. Actions tab > **Create release branch** > Run workflow. This creates `release` at the current tip of main (production is already built from main, so nothing changes yet).
2. Settings > Branches > Add branch protection rule, branch name pattern `release`:
   - tick **Require a pull request before merging**
   - tick **Require status checks to pass before merging**, then search and add **checks / SEO check**, **checks / Legal check** and **checks / Security check** (they appear after the first release PR has run them; run one first, or type the names)
   - tick **Do not allow bypassing the settings** if you want it to apply to admins too
3. Settings > Pages stays as it is: Deploy from a branch, `pages-prod`, `/ (root)`.
4. Optional: on the rule for `main`, add **No AI attribution** as a required check (open item in `articles/security-status.md`). Do not add SEO, Legal or Security to main: they must not run on ordinary dev pull requests.

## Releasing

1. Open the release pull request: run `scripts/open-release-pr.sh` (needs the GitHub CLI), or open `https://github.com/maxgerashenko/LLMeter/compare/release...main` and create the pull request with base `release` and compare `main`. Open it yourself, not from a workflow: a pull request opened by a workflow token does not start other workflows.
2. Wait for **SEO check**, **Legal check** and **Security check**. Each posts one short comment on the pull request (it is updated on every push). Failures block the merge once the checks are required; warnings are known open items from `articles/seo-keywords-by-page.md`, `articles/legal-status.md` and `articles/security-status.md`.
3. Look at the live preview of the release at `https://llmeter.fyi/pr/<number>/`.
4. Merge with **Create a merge commit** (not squash or rebase, so main and release do not drift apart). The publish workflow then builds the site, runs the three scripts once more as a gate, and updates `pages-prod`. Production is live a minute or two later.

## Rolling back

- **Fastest, no git change:** Actions > **Publish site to pages-prod** > Run workflow, and in the `ref` box put the commit of an earlier release (the commit hash of an earlier merge on the `release` branch). It rebuilds production from that commit. Run it again with `release` to go forward.
- **Permanent:** on the release pull request that went wrong, press **Revert**. That opens a pull request into `release`; merge it (the three checks run on it too) and production follows.
- **If publishing itself broke:** re-add the old Actions-based `pages.yml` from git history and set Pages source to GitHub Actions (see the notes on PRs #125 and #129).

## What each check looks at

| Check | Script | Looks at |
| --- | --- | --- |
| SEO check | `scripts/check-seo.py` | Built HTML: title, one H1, description, canonical, social tags, sitemap and robots, valid JSON-LD, data present in the HTML (not "Loading data"), broken internal links, and the page plan in `articles/seo-keywords-by-page.md` |
| Legal check | `scripts/check-legal.py` | Privacy notice, disclaimers, licence and source-terms items from `articles/legal-status.md`; decisions already taken must keep holding; new trackers, forms or images fail |
| Security check | `scripts/check-security.py` | Secrets in the repository, third-party scripts without integrity hashes, mixed content, security meta tags, workflow permissions, open items in `articles/security-status.md` |

Run any of them locally:

```
./scripts/build-prod.sh docs _prod local
python3 scripts/check-seo.py _prod        # also check-legal.py and check-security.py
python3 scripts/check-legal.py _prod --strict   # --strict makes warnings fail too
```

**Warnings and failures.** A known open item (for example "no privacy notice yet") is a warning, listed in `KNOWN_OPEN` at the top of each script. When it is fixed, delete it from that list: from then on it is a regression if it comes back. Anything not in the list that fails is a failure.

These checks are not legal advice and not a security audit. They catch regressions and keep the open items in front of whoever releases.
