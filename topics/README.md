# Topic briefs

One short brief per page of the LLMeter website. A daily research task reads these briefs to decide what is worth looking for.

## Site purpose

LLMeter collects public data about large language models and uses it to measure how models progress and which factors drive that progress. Rules that shape every page:

- All model comparisons use long coding tasks. Claude Sonnet 5.5 is the max tier (100%); the page then shows the best local (self-hostable) model per tier.
- Public sources only, primary sources first, every number linked to its source and read date.
- No numbers are typed into HTML: pages read the CSV files in `docs/data/` (copied from `data/` by `scripts/sync-site-data.sh`).
- Facts and opinions stay apart; estimates are labelled as estimates.

## Menu and briefs

| Menu | Page | Brief |
| --- | --- | --- |
| Local | Top Tier / All Tier (`index.html`) | [tiers.md](tiers.md) |
| Local | Fit | [fit.md](fit.md) |
| Local | Rack | [rack.md](rack.md) |
| Local | Runs | [runs.md](runs.md) |
| Local | Build | [build.md](build.md) |
| Cloud | All | [cloud.md](cloud.md) |
| Cloud | Rack | [cloud-rack.md](cloud-rack.md) |
| Finance | GDP, Software, Jobs | [economy.md](economy.md), [jobs.md](jobs.md) |
| Finance | Anthropic S-1 | [s1.md](s1.md) |
| Finance | Anthropic IPO | [ipo.md](ipo.md) |
| Research | Speed, Quality | [techniques.md](techniques.md) |
| Research | Horizon | [horizon.md](horizon.md) |
| Sources | Source graph | [sources.md](sources.md) |

## Brief format

Each brief has: **Covers** (what the page answers), **Data** (CSV files behind it), **Key numbers** (what a reader takes away, so a change is easy to spot), **Watch** (what new information would matter), **Sources** (where to look), **Last checked** (date of the last daily run that looked at this page, even if nothing changed).

## Daily run log

`topics/LOG.md` has one line per run: date, pages checked, outcome (PR link or "nothing relevant").
