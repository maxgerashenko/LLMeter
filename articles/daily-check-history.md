# Daily check history

One list of every daily research run, newest first, so you can scan it and pick what to build next. Updated at the end of every run (step 8 of `topics/TASK.md`). Raw one-line log: `topics/LOG.md`. Briefs: `topics/`.

## Open ideas (pick one)

Ideas that came out of a run and are not built yet. Remove a row when it is built or dropped. Order: most useful first.

| # | Idea | Page | From run | Source | Effort |
| --- | --- | --- | --- | --- | --- |
| 1 | Show the Q4 2026 METR horizons (GPT-6 Astra 40 h, Opus 5.5 39 h) as their own chart, kept apart from v1.1 because the method differs | Research > Horizon | 2026-12-08 | [METR Q4 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) | Medium |
| 2 | Add an insider sales table and a lock-up release schedule (data in `anthropic-insider-sales-2026-12-08.csv` and `anthropic-lockup-schedule-2026-12-17.csv`); confirm the schedule on the prospectus first | Finance > Anthropic IPO | 2026-12-17 | [report](https://www.regardsofwallstreet.com/news/anthropic-ant-lock-up-expiration-december-15-303-million-shares) | Small |
| 3 | DeepSeek V4.1 Flash 1214 (released 2026-12-14, MIT, 763B) reportedly scores 49 on the Coding Agent Index (1017 build: 36.8), tied with Kimi K3.1 Pro. Only a press report citing an Artificial Analysis post so far; add a row once AA's page shows Terminal-Bench 4.0 and FrontierCode 2.0 values | Local > Top Tier / All Tier | 2026-12-21 | [press](https://cryptobriefing.com/deepseek-v4-1-flash-coding-agent-index/), [model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | Small |

## Run history

| Date | Pages checked | Found | Changed | PR |
| --- | --- | --- | --- | --- |
| 2026-12-21 | ipo, horizon, tiers | Nothing verifiable: lock-up news matches the stored schedule, no new METR release; DeepSeek V4.1 Flash 1214 index score is press-only (idea 3) | None | none |
| 2026-12-17 | ipo, horizon, tiers | Anthropic lock-up release schedule (press); Dec 15 first big release, ANT $129.22 | Data file and brief only | see PR |
| 2026-12-08 | horizon, ipo, tiers, cloud | METR Q4 update (new method, GPT-6 Astra, Opus 5.5); Anthropic CFO Form 4 sale | Data files and briefs only | [#140](https://github.com/maxgerashenko/LLMeter/pull/140) (merged) |
| 2026-11-29 | s1, ipo, horizon, tiers, cloud | Anthropic S-1/A with Q3 2026 figures | S-1 data and brief | first run; PR link not recorded |

Pages never checked yet by a run: build, cloud-rack, economy, fit, jobs, rack, runs, sources, techniques.
