# Fit

**Covers:** which local models fit which hardware (Mac Studio / MacBook racks, DGX Spark), by weights size and context.
**Data:** `data/model-fit-2026-11-26.csv`, `data/models.csv`, `data/racks-2026-11-18.csv`, `data/rack-speed-2026-11-18.csv`.
**Key numbers:** weights size in GB per model and quant (for example Kimi K3.1 Pro about 1,509 GB at UD-Q4_K_XL, GLM-5.3 about 467 GB at Q4_K_M); rack memory pools.
**Watch:** new models in the top tiers and their size; new quants; new Macs or Sparks with more memory; published context lengths (some are assumed at 262,144).
**Sources:** Hugging Face model cards, Unsloth and MLX quant listings, Apple and NVIDIA spec pages.
**Last checked:** never
