# Legal status of LLMeter

**Last review:** 2026-12-01 (review 1, first review). **Next review:** 2027-03-01, or sooner after any change listed under "When to review again".

> **This is a working review, not legal advice.** It was written by going through the repository, the site code, pull requests, issues and project threads, and by applying a general compliance and risk framework. It was not written or checked by a lawyer. The site owner's country, business form and visitor locations are not recorded anywhere, so several findings say "unknown". Where a finding matters, have it checked by a qualified lawyer in the owner's jurisdiction.

This file is the repository's record of the last legal review and of the legal decisions taken so far. It is a working document, not a page of the public site. Each new review adds a row to the history table, updates the findings and decisions, and moves closed actions out of the open list.

## What was reviewed

| Area | What was looked at |
| --- | --- |
| Privacy and analytics | `docs/assets/analytics.js` (Google Analytics 4 on every page), all pages for a privacy notice or cookie notice, the opt-out, PRs #72, #73, #99 and issue #120 |
| Third-party data and terms | `RESOURCES.md` (11 source groups), `data/` and its public copy in `docs/data/`, `sources/anthropic-s1-2026-10-26.txt`, the Model Fit page's reuse of an MIT-licensed calculator |
| Names, logos, trademarks | Model, company and hardware names across the site and data; `docs/assets/og.png`; any other images; the footer |
| Finance pages | Economy, Finance (Anthropic S-1), Jobs, IPO and Anthropic pages, for financial-advice wording, estimates and forward-looking statements |
| Repository | Licence file, repository visibility, the attribution rule and its check |
| Domain and hosting | The Cloudflare audit thread (2026-11-30) and the custom domain `llmeter.fyi` |

**Method:** the compliance check and legal risk assessment skills (severity 1 to 5 times likelihood 1 to 5; 1 to 4 Low, 5 to 9 Medium, 10 to 15 High, 16 to 25 Critical).

**Limits of this review:**
- The live site could not be reached from the review environment, so nothing was tested in a browser. Cookie and request behaviour is read from the code, not observed.
- The terms of use of third-party data sources were not opened and read. Findings about them say what should be checked.
- No analytics dashboard or Google account settings were seen.

## Summary

There is no Critical finding. The main gap is that the site sends visitor data to Google Analytics with no privacy notice, no cookie notice or consent step, and an opt-out that only works for people who know to type a console command. For visitors in the EU, EU-style law or the UK this is the most likely thing to draw a complaint. The finance pages carry no "not investment advice" statement. Reuse of third-party data and the terms behind it are not recorded.

## Findings by risk level

| ID | Area | Finding | Sev | Lik | Score | Level |
| --- | --- | --- | --- | --- | --- | --- |
| L-01 | Privacy | Google Analytics 4 loads for everyone (except Do Not Track, Global Privacy Control or the opt-out flag) before any consent. **Addressed 2026-12-01 in part:** privacy page with a visible opt-out; no prior-consent step or cookie banner | 3 | 4 | 12 → 6 | Medium (was High) |
| L-02 | Privacy | No privacy notice anywhere on the site. **Addressed 2026-12-01:** `docs/privacy.html`, linked in every page footer. Owner contact email still a placeholder (see L-11, A-07) | 3 | 4 | 12 → 3 | Low (was High) |
| L-03 | Finance | Finance, Jobs, IPO and Economy pages have no "not investment advice" or "no warranty" statement; estimates are labelled only in places | 4 | 2 | 8 | Medium |
| L-04 | Third-party data | Data from StockAnalysis, Motley Fool, Yahoo and similar pages is copied into published CSV files; their terms on reuse were not checked | 3 | 3 | 9 | Medium |
| L-05 | Third-party data | Artificial Analysis scores are republished (Cloud pages, `data/models.csv`); the terms and required attribution were not checked | 3 | 3 | 9 | Medium |
| L-06 | Names | Third-party model, company and hardware names are used (Claude, Qwen, DeepSeek, Apple, NVIDIA and others) in a descriptive way; no non-affiliation notice beyond "independent project" | 3 | 2 | 6 | Medium |
| L-07 | Repository | The repository is public and has no licence file, so the default is all rights reserved: others cannot lawfully reuse the code, articles or data, and the site does not say how its data may be used | 2 | 3 | 6 | Medium |
| L-08 | Third-party data | Video-derived numbers (three YouTube videos) and a saved copy of the Anthropic S-1 text (1.5 MB) are stored in the repository | 2 | 2 | 4 | Low |
| L-09 | Privacy | Cloudflare and GitHub Pages also process visitor requests (IP addresses, logs); not described anywhere | 2 | 2 | 4 | Low |
| L-10 | Content | Pages with firm-looking figures about named listed companies and a company in an IPO could be read as statements of fact; some figures are the project's own estimates | 3 | 2 | 6 | Medium |
| L-11 | Disclosure | The site does not say who runs it, where, or how to make a request (needed by some countries' rules for websites, and for privacy requests) | 2 | 3 | 6 | Medium |

No finding scored Critical (16 or more). No finding needs outside counsel on its own, but L-01 and L-02 are the ones to put in front of a lawyer if the owner expects significant EU or UK traffic.

### Details

**L-01 and L-02, analytics and privacy notice (addressed 2026-12-01; was High).** Update 2026-12-01: `docs/privacy.html` describes what Google Analytics collects, what is not collected, and how to opt out; it has a toggle that sets or clears the `llmeter-analytics-optout` flag, and `?ga_off=1` / `?ga_on=1` do the same on any page. Every page footer (and the 404 page, which now also loads analytics) links to it. Still open: no consent step or cookie banner, so EU/UK visitors are only covered by the opt-out and the Do Not Track / Global Privacy Control signals; a banner (or a cookieless setup) is advisable if significant EU or UK traffic is expected (see A-10). The points below describe the state before this change.
- `docs/assets/analytics.js` loads Google Tag Manager and sends page views to GA4 (ID in the file) on every page. It skips loading only when the browser sends Do Not Track, when Global Privacy Control is on, or when `localStorage` holds `llmeter-analytics-optout=1`. A visitor can set the flag only by typing a console command; nothing on the site tells them how.
- GA4 normally sets first-party cookies and shares data with Google. Under the EU ePrivacy rules and the GDPR (and the UK equivalents), analytics cookies generally need consent first, and the site must say what it does. Some US state laws (for example California) require a notice and an opt-out for sharing. Whether those laws apply to this site depends on where the owner and the visitors are, which is unknown.
- The `?ga_off=1` opt-out (PR #99) was written and closed without merging on 2026-11-25 (see decision D-03). So the only opt-out is the console command.
- Mitigating: no accounts, no forms, no ads, no cross-site profile built by the project; the project honours two browser privacy signals, which many regulators view favourably; GA4 does not store full IP addresses by default.
- Not known: whether Google Signals, advertising features or data sharing are switched on in the GA4 property, the retention period set there, and whether a data processing agreement with Google was accepted in the account.

**L-03 and L-10, finance wording (Medium).** The Finance page summarises the Anthropic S-1 (a public SEC filing) and adds the project's own sum. The IPO page gives holders, lock-up dates and values, and says some bars are "rough estimates". The Economy page says "Directional estimates, not forecasts", and the Jobs page says "The estimates use stated assumptions and are not measurements". These are good local statements, but there is no site-wide line saying the content is for information only, is not investment, tax or legal advice, may contain errors and carries no warranty. Because the IPO page covers a security a visitor could trade, an investment-advice disclaimer matters more there than elsewhere.

**L-04 and L-05, third-party data (Medium).** Facts such as a market value or a score are generally not protected by copyright in many countries, but a site's terms of use can still forbid scraping or republishing, and the EU recognises database rights over substantial extractions. The repository stores compiled tables (`data/trillion-companies-2026-11-20.csv`, `data/models.csv` and others) and publishes copies in `docs/data/`. Each row links to its source, which is a point in the project's favour, and the project's rule is to use public sources only. What is missing is a record, per source, of the terms checked and the result.

**L-06, names and trademarks (Medium).** The site names products and companies only to describe them (nominative use). It uses no third-party logo: the only image is the project's own social card (`docs/assets/og.png`, a rounded square and bars with the text LLMeter). Risk rises if a logo is added, if a page looks like the owner's own product, or if "LLMeter" itself clashes with an existing mark (not searched). The footer says "LLMeter is an independent project", which helps; a plain "not affiliated with or endorsed by the companies named" line would help more.

**L-07, repository licence (Medium).** There is no `LICENSE` file. Nothing breaks, but readers cannot tell what they may reuse, and the project's own data (the benchmark runs, the tiers) is part of what it publishes. This is a choice for the owner (for example MIT for code, a Creative Commons licence for articles and data), not a fault.

**L-08 and the MIT calculator.** The Model Fit page credits the LLM Inference Calculator under its MIT licence, with copyright holder and licence link; that meets the licence's attribution requirement as far as the page text shows. The S-1 text is a public record filed with the SEC. The three YouTube videos are cited as sources and only numbers read from them are stored, not the videos or transcripts (see RESOURCES.md items 8 to 10); item 8 still has no link ("link not yet supplied").

## Decisions already made

| ID | Date | Decision | Why | Where |
| --- | --- | --- | --- | --- |
| D-01 | 2026-11-17 | Use public sources only; never add private, leaked or copied paywalled material; cite every data point | Keep data defensible and checkable | AGENTS.md rules |
| D-02 | 2026-11-19 | Add Google Analytics 4 (ID set in `analytics.js`), honouring Do Not Track, Global Privacy Control and a manual opt-out flag; added by the SEO work | Understand traffic; respect privacy signals | PRs #72, #73; thread "Add Google Analytics and SEO" |
| D-03 | 2026-11-25 | Drop the `?ga_off=1` opt-out. Max asked for it, then said "drop". PR #99 was closed unmerged (branch `ga-off-optout` kept). The thread's own reading of "drop" was dropping the opt-out; Max did not correct it | Not recorded. Treat this as a decision that should be confirmed (see action A-02) | PR #99; thread "Add ga_off opt-out for Analytics" |
| D-04 | 2026-11-19 (repeated), 2026-11-30 | No mention of the coding tool, its vendor or any AI assistant in commits, PR text, comments, branch names, authors or files; enforced by a PR check. Model names that are subject matter stay | Owner's standing rule on authorship and presentation | AGENTS.md; thread "Add No AI attribution PR check" |
| D-05 | 2026-11-22 | Use the custom domain `llmeter.fyi` on GitHub Pages; ask for HTTPS enforcement | Own the address; encrypt traffic | Threads "Configure llmeter.fyi custom domain", "Add GitHub issue to enforce HTTPS" |
| D-06 | 2026-11-30 | Cloudflare hardening: SPF `-all`, DMARC reject, null MX, CAA for Let's Encrypt, DNSSEC, minimum TLS 1.2. Proxy, HSTS and bot settings left alone | Stop the domain being spoofed in email; secure DNS | Thread "Audit Cloudflare security and privacy settings" |
| D-07 | 2026-11-26 | Credit the MIT-licensed LLM Inference Calculator on the Model Fit page (author, year, licence) | Meet the licence's attribution condition | PR #104; `docs/fit.html` |
| D-08 | 2026-11-17 onward | Show "LLMeter is an independent project, source on GitHub" in the footer; label estimates and unmeasured numbers as estimates | Be clear the project is not a vendor's and not all figures are measured | Footer; Rack, IPO, Jobs, Economy pages |

No earlier decision on a privacy notice, cookie consent, a financial disclaimer, a repository licence, trademark use or third-party terms was found in the repository, its pull requests and issues (numbers up to #124), or the project threads (92 listed at review time). Those are open, not decided.

## Open actions

| ID | Action | Owner | Priority | Related |
| --- | --- | --- | --- | --- |
| A-01 | **Done 2026-12-01 (notice and opt-out; consent step still open, see A-10).** Decide whether to keep Google Analytics. If kept: add a short privacy notice page and link it in the footer; add a consent step or switch to a cookieless setup (for example no GA cookies, or a cookieless analytics tool) | Max (decision); an agent can then draft and build it | High | L-01, L-02 |
| A-02 | **Done 2026-12-01:** Max asked for a visible opt-out; the privacy page and `?ga_off=1` / `?ga_on=1` provide it (not PR #99's code). Confirm the `?ga_off=1` decision. If an opt-out is wanted, reopen PR #99 or its branch and link the instructions from the privacy notice | Max | High | D-03, L-01 |
| A-03 | Check the GA4 property settings: Google Signals off, data retention at the minimum, data sharing settings reviewed, Google's data processing terms accepted, IP handling as expected | Max (only the account owner can see them) | High | L-01 |
| A-04 | Add a site-wide footer line: information only, not investment, tax or legal advice, no warranty, estimates are estimates, not affiliated with or endorsed by the companies named | Max approves wording; an agent builds it (a site change, not made in this review) | Medium | L-03, L-06, L-10 |
| A-05 | Read the terms of use of Artificial Analysis, StockAnalysis, The Motley Fool, Yahoo Finance, Stocktwits and the other sources in `RESOURCES.md`; record, per source, whether reuse of its figures is allowed and what attribution it asks for | Agent can fetch and summarise; Max or a lawyer judges the result | Medium | L-04, L-05 |
| A-06 | Choose a licence for the code, the articles and the data, and say on the site how the data may be reused | Max | Medium | L-07 |
| A-07 | Add the owner or contact line (a name or alias and a contact address) to the privacy notice or footer, for data requests and takedown requests | Max | Medium | L-11 |
| A-08 | Search for existing trademarks on "LLMeter" in the owner's markets and in classes for software and information services | Max or a lawyer | Low | L-06 |
| A-09 | Add the missing link for RESOURCES.md item 8 (video not yet linked) or note why there is none | Agent, when Max supplies the link | Low | L-08 |
| A-10 | If significant EU or UK traffic is expected, have a lawyer review the notice and consent design (A-01) before launch of any promotion | Max | Conditional | L-01, L-02 |

## When to review again

Run a new review after any of these: a new tracker, form, comment box, account or newsletter is added; a logo or third-party image is added; a new finance page or a new data source is added; an analytics setting or the domain changes; a complaint, takedown request or data request arrives; the owner's country or business form changes; or three months pass.

## History

| Date | Review | Scope | Result |
| --- | --- | --- | --- |
| 2026-12-01 | 1 (first) | Privacy and analytics, third-party data and terms, names and trademarks, finance pages, repository, domain | 0 Critical, 2 High, 7 Medium, 2 Low findings; 8 decisions recorded; 10 open actions. No site pages changed |
| 2026-12-01 | Update | Privacy notice and analytics opt-out added (`docs/privacy.html`, footer links, 404 analytics) | L-01 and L-02 addressed in part (notice and opt-out); A-01 and A-02 done; consent step and owner contact email still open |

## How to update this file

1. Re-read the pages and files named under "What was reviewed", plus pull requests, issues and project threads opened since the last row of the history table.
2. Update each finding's score and level, add new findings with the next L- number, and mark closed findings as closed with the date.
3. Add each new decision with its date, reason and source under "Decisions already made". Never rewrite an old decision; add a new one that replaces it.
4. Close finished actions, add new ones with an owner, and add a history row.
5. Keep the "working review, not legal advice" statement at the top.
