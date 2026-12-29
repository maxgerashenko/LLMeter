# Top Tier / All Tier (index.html)

**Covers:** the best local model per intelligence tier (Max, T4 to T0), measured on long coding tasks as % of Sonnet 5.5. All Tier lists every model.
**Data:** `data/long-coding-tasks-2026-11-17.csv`, `data/models.csv` (built by `scripts/build_models.py`). Tier bands: Max 100%, T4 >=75%, T3 55-75%, T2 40-55%, T1 20-40%, T0 <20%.
**Key numbers:** long-coding score = Artificial Analysis Coding Agent Index v2.1 plus Terminal-Bench 4.0 and FrontierCode 2.0, as % of Sonnet 5.5; Claude Fable 5.2 reads 103-104%.
**Watch:** new open-weights models with a long-coding score; changes to the Coding Agent Index; new local models that beat a tier leader; benchmark version changes.
**Sources:** artificialanalysis.ai (coding agents, models), LLM Sizer, developer model cards on Hugging Face.
**New open models (2026-12-29):** DeepSeek V4.1 Flash 1214 (2026-12-14, MIT) reported at Coding Agent Index 49, up from 36.8 for the 1017 build, tying Kimi K3.1 Pro (48.6); Muse Glimmer 1.5 (30B, Apache 2.0, 2026-12-18) at 36. Press reports of Artificial Analysis posts; rows in `data/coding-agent-index-update-2026-12-29.csv`, not yet in `models.csv` (needs AA Terminal-Bench and FrontierCode values on the v2.1 basis to compute the long-coding score and tier; the 1214 build probably moves up from the 1017 estimate).
**Last checked:** 2026-12-29
