# Horizon (horizon.html)

**Covers:** how much expert work a model can do on its own: METR time horizons (p50 and p80 minutes).
**Data:** `data/metr-time-horizons-1-1.csv` (METR-Horizon v1.1; METR page last updated 2026-09-08 when read).
**Key numbers:** GPT-4 p50 4 min; Claude 3 Opus p50 4 min; no Sonnet 5.x or open-weights models in v1.1 at last read.
**Watch:** a new METR release or model added, new METR methodology (v1.2 or later), new models measured.
**Sources:** metr.org/time-horizons, metr.org blog, benchmark_results YAML.
**Q4 2026 update (METR, 2026-11-20):** new method (TH1.1 + TH2 pooled, MCI). 50% horizons: GPT-6 Astra 40 h, Opus 5.5 39 h (wide CIs). Rows in `data/metr-q4-2026-capability-update.csv`; not on the page yet because the method differs from v1.1.
**Last checked:** 2026-12-29 (no new METR release found)
**Open item (2026-12-04):** METR Q4 2026 update (https://metr.org/blog/2026-11-20-q4-2026-capability-update/) reports pooled TH1.1+TH2 p50 of about 40 h for GPT-6 Astra and 39 h for Opus 5.5 (p80 only in a figure). Different suite from v1.1, so not added to the CSV until METR publishes comparable p50 and p80 values.
