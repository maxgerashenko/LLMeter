# Top Tier / All Tier (index.html)

**Covers:** the best local model per intelligence tier (Max, T4 to T0), measured on long coding tasks as % of Sonnet 5.5. All Tier lists every model.
**Data:** `data/long-coding-tasks-2026-11-17.csv`, `data/models.csv` (built by `scripts/build_models.py`). Tier bands: Max 100%, T4 >=75%, T3 55-75%, T2 40-55%, T1 20-40%, T0 <20%.
**Key numbers:** long-coding score = Artificial Analysis Coding Agent Index v2.1 plus Terminal-Bench 4.0 and FrontierCode 2.0, as % of Sonnet 5.5; Claude Fable 5.2 reads 103-104%.
**Watch:** new open-weights models with a long-coding score; changes to the Coding Agent Index; new local models that beat a tier leader; benchmark version changes.
**Sources:** artificialanalysis.ai (coding agents, models), LLM Sizer, developer model cards on Hugging Face.
**Candidates (2027-01-01):** DeepSeek V4.1 Flash 1214 (released 2026-12-14, MIT, 552B) scores 49 on the Coding Agent Index, up from 37, tying Kimi K3.1 Pro; Meta Muse Glimmer 1.5 (2026-12-18, Apache 2.0) scores 36. Secondary reports of Artificial Analysis posts; index version, Terminal-Bench 4.0 and FrontierCode 2.0 not read, so not in `models.csv` yet. Rows in `data/open-model-candidates-2027-01-01.csv`.
**Last checked:** 2027-01-01
