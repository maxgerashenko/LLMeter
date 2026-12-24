# Top Tier / All Tier (index.html)

**Covers:** the best local model per intelligence tier (Max, T4 to T0), measured on long coding tasks as % of Sonnet 5.5. All Tier lists every model.
**Data:** `data/long-coding-tasks-2026-11-17.csv`, `data/models.csv` (built by `scripts/build_models.py`). Tier bands: Max 100%, T4 >=75%, T3 55-75%, T2 40-55%, T1 20-40%, T0 <20%.
**Key numbers:** long-coding score = Artificial Analysis Coding Agent Index v2.1 plus Terminal-Bench 4.0 and FrontierCode 2.0, as % of Sonnet 5.5; Claude Fable 5.2 reads 103-104%.
**Watch:** new open-weights models with a long-coding score; changes to the Coding Agent Index; new local models that beat a tier leader; benchmark version changes.
**Sources:** artificialanalysis.ai (coding agents, models), LLM Sizer, developer model cards on Hugging Face.
**New (2026-12-24):** DeepSeek V4.1 Flash 1214 (open, MIT, 552B/16B active, released 2026-12-14): Coding Agent Index 49 (was 37 for the 1017 build), Intelligence Index 41 (was 32), per Artificial Analysis via press. Artificial Analysis now uses Terminal-Bench 4.1, so the table needs a re-read of all rows before the 1214 build is added; row in `data/deepseek-v4-1-flash-1214-2026-12-24.csv`, not yet in `models.csv`.
**Last checked:** 2026-12-24
