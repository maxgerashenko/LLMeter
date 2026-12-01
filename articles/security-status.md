# Security status

Last check: **2026-11-30** (Cloudflare audit, read-only, then fixes applied the same day). This report was compiled on 2026-12-01 from that audit and from the repository. The checks were **not re-run** for this report.

This file is kept in the repository on purpose and is not a page on the site. It lists open security items, and publishing those would help the wrong readers. If Max wants a public page, publish only the "Done" and "What is protected" parts.

No secrets, tokens or account ids belong in this file.

## What was checked

| Area | Method | Date |
|---|---|---|
| Cloudflare zone for llmeter.fyi: DNS records, TLS settings, email records, DNSSEC, WAF and DDoS rulesets, bot settings | Cloudflare connector, read-only | 2026-11-30 |
| Cloudflare account: two-factor sign-in, members, Workers | Cloudflare connector, read-only | 2026-11-30 |
| Pull request text and commits for AI attribution lines | "No AI attribution" check (PR #122) | Runs on every PR since 2026-11-30 |
| GitHub repository settings (Pages, branch protection) | Not readable from the cloud session | Never checked by a tool |

**Not checked:** Cloudflare API tokens (listing was denied), Global API Key use, account login sessions, legacy firewall rules (retired API), whether Web Analytics or Zaraz is used, the other four zones and two tunnels on the account (not part of this project), and the live site's response headers (the cloud session cannot reach `llmeter.fyi`).

## Findings by severity

| # | Severity | Finding (as found on 2026-11-30) | Status |
|---|---|---|---|
| 1 | Medium | No SPF, DMARC or MX records, so anyone could send mail that looks like it comes from the domain | **Fixed** 2026-11-30 |
| 2 | Medium | DNSSEC disabled | **Switched on**, activation not yet confirmed |
| 3 | Low | Minimum TLS version was 1.0 | **Fixed** (now 1.2) |
| 4 | Low | "Enforce HTTPS" in the repo's Pages settings not confirmed on. Always Use HTTPS and HSTS in Cloudflare do nothing while records are DNS-only | **Open** |
| 5 | Low | No CAA record | **Fixed** (Let's Encrypt only) |
| 6 | Info | Bot and AI-crawler protection off | Accepted: public data site |
| 7 | Low | PR hygiene: the "No AI attribution" check exists but is not yet required for merging | **Open** |

## Actions done

- SPF set to `v=spf1 -all` (no server may send mail for the domain).
- DMARC set to `p=reject` with strict alignment.
- Null MX record added (the domain accepts no mail).
- CAA record allows only `letsencrypt.org` to issue certificates.
- Minimum TLS set to 1.2.
- DNSSEC enabled in Cloudflare. Each change was read back after it was made.
- "No AI attribution" PR check added and merged (PR #122, 2026-11-30). It scans PR title, body, branch name, comments, review text, commit messages and commit authors. File contents are not scanned.

## Actions still open

| Action | Who | Where | Notes |
|---|---|---|---|
| Tick **Enforce HTTPS** | Max | Repo Settings > Pages | Issue #90 was closed on 2026-11-25, but the 2026-11-30 audit still listed this as open. Please confirm. |
| Confirm DNSSEC reads **active** | Max (or a re-run of the audit) | Cloudflare > DNS > Settings > DNSSEC | The domain is registered at Cloudflare, so the DS record should be added automatically. If it is still pending after about an hour, a DS record must be copied to the registrar by hand. |
| Add **No AI attribution** as a required status check | Max | Repo Settings > Branches > rule for `main` | Needs repository admin rights. Until then the check can fail without blocking a merge. |
| Check Cloudflare **API tokens** (age, scope, expiry) | Max | Cloudflare > My Profile > API Tokens | The connector could not list them. |
| If GitHub Pages ever fails to renew its certificate, add `digicert.com` as a second CAA issuer | Whoever sees it | Cloudflare > DNS | Let's Encrypt as the Pages issuer was believed, not confirmed. |

## Detections

Detection means something that watches for a problem, not a one-off audit.

| Detection | What it catches | State |
|---|---|---|
| "No AI attribution" check (`.github/workflows/no-ai-attribution.yml`) | Tool-attribution lines and tool-name branch prefixes in PRs and commits | Active, not yet blocking |
| Cloudflare audit | DNS, TLS, email and account settings drift | Manual, run on request. Last run 2026-11-30 |
| Alerts for the domain or repo (certificate expiry, DNS changes, secret scanning) | | **None set up.** Worth adding if Max wants ongoing monitoring |

Nothing hostile was detected in either audit: no dangling DNS records, no unknown members on the account (one member, two-factor on), no Workers deployed.

## History

| Date | Event | Result |
|---|---|---|
| 2026-11-22 | Custom domain `llmeter.fyi` configured; issue #90 opened for Enforce HTTPS | Domain live |
| 2026-11-25 | Issue #90 closed | Settings not verified afterwards |
| 2026-11-30 | Cloudflare read-only audit | 2 medium, 3 low findings |
| 2026-11-30 | Fixes applied: SPF, DMARC, null MX, CAA, TLS 1.2, DNSSEC | 5 fixed, DNSSEC pending |
| 2026-11-30 | PR #122 merged: No AI attribution check | Check active, not required |
| 2026-12-01 | This report written from the above, no new checks | Open items listed |

## How to refresh

Run the Cloudflare security audit (read-only), re-read the repo settings by hand (Pages and branch protection are not visible to the cloud session), then update the tables above and add a row to History.
