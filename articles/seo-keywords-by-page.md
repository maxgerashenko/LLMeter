# SEO keywords by page

Draft for review. Nothing on the site was changed; this is a planning doc.

Date: 2026-12-01. Site: https://llmeter.fyi/ (also https://maxgerashenko.github.io/LLMeter/).

## How to read this

- **Current title, H1 and description** are read from `docs/*.html` on main (set by `scripts/apply-seo.py`). Most H1s are visually hidden (`sr-only`).
- **Target keywords** are my proposal, based on what each page shows. They are guesses about search phrasing, not measured volume. No keyword tool was available, so volume and difficulty are not given. Search Console data (issue #119) will replace these guesses with real queries.
- **Competes with** comes from the competitor research in `seo/competitor-seo-report-2026-11-30.md` (project files) and issues #108 to #121. Sites marked *(research)* were seen in that report. Sites marked *(my guess)* were not checked and should be verified with a search.
- "Win chance" is a rough call: High = narrow topic few pages cover; Medium = some strong pages; Low = big brands own it.

## Where the competitors are strong (from the research)

| Query area | Who showed up |
|---|---|
| compare LLM models, leaderboard, intelligence index | Artificial Analysis, LLM Stats, aimultiple.com, aiven.io, dataconomy.com |
| LLM API pricing per million tokens | getdeploying.com/llms, G2, CloudZero, aimultiple, inference.net, intuitionlabs.ai |
| local LLM tokens per second on Mac | llmcheck.net/benchmarks, Tom's Hardware, mljourney.com, markaicode.com, small github.io and vercel.app dashboards |
| the name "LLMeter" | Product Hunt, Slashdot, SourceForge, pub.dev and npm pages for other products with a similar name |

The "local LLM speed on Apple Silicon" space is won by narrow single-purpose pages, which is where LLMeter can compete. Pages that sit near big brands (cloud leaderboard, pricing) are the hardest.

## Site-wide keyword

- Brand: "LLMeter local LLM benchmark for coding" (issue #121). The bare name collides with other products, so always pair it with a qualifier.
- Theme shared by Local pages: "long coding tasks", with Claude Sonnet 5.5 as 100%.

## Pages

Menu position follows `docs/assets/nav.js`.

### 1. Home, Local > Top Tier and All Tier (`index.html`, sub-tabs `#top` and `#all`)

| Field | Value |
|---|---|
| About | Open-weights models grouped into tiers by long-coding score against Sonnet 5.5, with a best pick per tier and size on disk. Top Tier shows each tier's leader; All Tier lists every model. |
| Title now | LLMeter: best local AI model per tier for coding |
| H1 now (hidden) | Best local AI model per tier for long coding tasks |
| Description now | Best local AI model per tier for long coding tasks: open-weights models grouped by intelligence against Claude Sonnet 5.5, with size on disk. See the top pick. |
| Primary keywords | best local LLM for coding; best local AI model for coding; best open-weights coding model |
| Secondary keywords | local LLM by hardware tier; best coding LLM to run locally; open source LLM coding benchmark; Terminal-Bench local models; LLMeter local LLM benchmark |
| Longer-tail ideas | best local LLM for coding 64 GB; best local coding model for Mac; local model vs Claude Sonnet 5.5 for coding |
| Competes with | LLM Stats leaderboard *(research)*; Artificial Analysis leaderboards *(research)*; r/LocalLLaMA threads and "best local LLM 2026" blog posts *(my guess)*; Hugging Face model pages *(my guess)* |
| Win chance | Medium. "Best local LLM for coding" is busy, but a per-tier view against one fixed baseline is rare. |
| Proposed (issue #112) | Title "Best Local LLM for Coding by Hardware Tier (2026)" |

### 2. Local > Fit (`fit.html`)

| Field | Value |
|---|---|
| About | Pick a tier or search a model; shows memory needed at maximum context and which Mac and DGX Spark setups can hold it, with tokens per second (measured or estimated). |
| Title now | LLMeter: which local AI models fit your Mac or DGX |
| H1 now (hidden) | Which local AI models fit which hardware |
| Description now | Pick a tier and model: see the memory needed at maximum context and which Mac and DGX Spark setups fit it, with tokens per second measured or estimated. |
| Primary keywords | what LLM fits my Mac; can I run LLM locally; local LLM memory requirements |
| Secondary keywords | LLM VRAM calculator; how much RAM for local LLM; LLM KV cache memory at 256k context; run Qwen/Kimi/GLM on Mac Studio; DGX Spark which models fit |
| Longer-tail ideas | best local model for coding at 24 GB / 64 GB / 128 GB (issue #110 lists per-RAM pages as a later idea) |
| Competes with | llmcheck.net *(research)*; LLM memory/VRAM calculators such as the one this page's method is adapted from (alexziskind1/llm-inference-calculator) *(my guess)*; "can I run it" style tools *(my guess)* |
| Win chance | Medium. Calculators are common, but few tie memory to named Macs and to a coding-quality tier. |

### 3. Local > Rack (`rack.html`)

| Field | Value |
|---|---|
| About | Tokens per second for each tier's best model on Mac Studio M5 Ultra, M5 Max, M5 Pro (Mac mini), M1 Ultra and DGX Spark. Measured or estimated, with a source per number. |
| Title now | LLMeter: local AI speed in tokens per second |
| H1 now (hidden) | Local AI speed on Mac and DGX Spark racks |
| Description now | Local AI speed in tokens per second for each tier's best model on Mac Studio M5 Ultra, M5 Max, MacBook Pro M5 Pro, M1 Ultra and DGX Spark. Compare the racks. |
| Primary keywords | local LLM tokens per second Mac; Apple Silicon LLM benchmarks; M5 Max LLM speed |
| Secondary keywords | M5 Ultra LLM tokens per second; DGX Spark LLM benchmark; M1 Ultra local LLM; Mac Studio vs DGX Spark LLM; MLX Thunderbolt 5 cluster tokens per second |
| Longer-tail ideas | M5 Max vs M1 Ultra for local LLMs (issue #110) |
| Competes with | llmcheck.net/benchmarks (title: "Apple Silicon LLM Benchmarks ... M1-M6") *(research)*; Tom's Hardware, mljourney.com, markaicode.com *(research)*; small github.io and vercel.app dashboards *(research)*; llama.cpp Apple Silicon discussion #4167 *(my guess)* |
| Win chance | Medium to High. This is the "narrow page" space the research says small sites win, but llmcheck has far more chips and models. |
| Proposed (issue #112) | Title "Local LLM Speed on Apple Silicon: Tokens per Second (2026)" |

### 4. Local > Runs (`runs.html`)

| Field | Value |
|---|---|
| About | Results of the LLMeter long coding suite run on a MacBook Pro M5 Pro 64 GB: score, speed and memory per model, as chart and table. |
| Title now | LLMeter: local LLM coding benchmark results |
| H1 now (hidden) | Local model runs on the LLMeter coding suite |
| Description now | Local LLM coding benchmark results on a MacBook Pro M5 Pro 64 GB: score, speed and memory for each model run on the LLMeter long coding suite. See every run. |
| Primary keywords | local LLM coding benchmark; LLM coding benchmark results MacBook Pro |
| Secondary keywords | Qwen3-Coder benchmark local; speculative decoding draft model speed; GGUF vs MLX coding score; M5 Pro 64 GB LLM |
| Competes with | llmcheck.net *(research)*; Artificial Analysis and LLM Stats coding benchmarks (they cover cloud and lab-run scores, not a personal laptop) *(research)*; Hugging Face model cards and Reddit run reports *(my guess)* |
| Win chance | High for the narrow phrases (own measured runs), Low for the generic "coding benchmark" phrase. |

### 5. Local > Build (`research.html`)

| Field | Value |
|---|---|
| About | Which local build choices matter most, ranked by measured effect: quantization, QAT, dense vs MoE, model size, thinking, speculative decoding, caching, runtime. Bar chart plus detail table with sources. |
| Title now | LLMeter: local LLM build choices ranked by effect |
| H1 now (hidden) | Local AI build choices ranked by measured effect |
| Description now | Local AI build choices ranked by measured effect: quantization, QAT, dense or MoE, size, thinking, speculative decoding, caching and runtime, with sources. |
| Primary keywords | local LLM setup guide; how to make local LLM faster; quantization effect on quality |
| Secondary keywords | dense vs MoE local LLM; speculative decoding speedup local; QAT vs post-training quantization; llama.cpp vs MLX speed; best quantization for coding |
| Competes with | llama.cpp and MLX docs and discussions *(my guess)*; r/LocalLLaMA guides *(my guess)*; blog posts on quantization trade-offs (markaicode.com, mljourney.com seen for nearby queries) *(research)* |
| Win chance | Low to Medium. Guides are plentiful; the "ranked by % effect" format is the differentiator. |

### 6. Cloud > All (`cloud.html`)

| Field | Value |
|---|---|
| About | Cloud and local models on one chart, ranked by Artificial Analysis Intelligence Index. |
| Title now | LLMeter: AI models ranked by Intelligence Index |
| H1 now (hidden) | AI models ranked by Intelligence Index |
| Description now | AI models ranked by Artificial Analysis Intelligence Index, cloud and local side by side, so you can compare frontier and open-weights models in one chart. |
| Primary keywords | LLM leaderboard; compare LLM models; AI models ranked by intelligence |
| Secondary keywords | Artificial Analysis Intelligence Index; LLM API pricing and intelligence compared; open-weights vs frontier models; LLM price per million tokens |
| Competes with | Artificial Analysis /leaderboards/models; LLM Stats ("LLM Leaderboard 2026: Compare 300+ Top AI Models"); getdeploying.com/llms ("LLM API Pricing: Compare 207 Models (2026)"); aimultiple.com, aiven.io *(all research)* |
| Win chance | Low. These sites have hundreds of models and big link profiles. Better use: a supporting page that links into the Local pages. |
| Proposed (issue #112) | Title "LLM API Pricing and Intelligence Compared (2026)". Check the real model count first; competitors list 200+. |

### 7. Cloud > Rack (`cloud-rack.html`)

| Field | Value |
|---|---|
| About | Datacenter racks and 8-GPU servers compared by memory, bandwidth, coding agents served, tokens per second and price. |
| Title now | LLMeter: AI datacenter racks, agents and price |
| H1 now (hidden) | AI scaling: cloud racks, agents served and price |
| Description now | AI scaling in the datacenter: racks and 8-GPU servers compared by memory, bandwidth, coding agents served, tokens per second and price. See what a rack buys. |
| Primary keywords | AI datacenter rack comparison; GB300 NVL72 price; how many coding agents per GPU |
| Secondary keywords | 8-GPU server LLM tokens per second; cost to run coding agents; AI inference rack cost per token |
| Competes with | getdeploying.com (GPU and LLM pricing) *(research)*; NVIDIA product pages and news coverage *(my guess)*; SemiAnalysis and similar analyst posts *(my guess)* |
| Win chance | Medium for the unusual "agents served per rack" angle; Low for plain hardware names. |

### 8. Finance > Anthropic S-1 (`finance.html#anthropic-s1`)

| Field | Value |
|---|---|
| About | Anthropic's S-1 (filed 2026-10-26): revenue growth, compute spend and commitments, charted with sources. `anthropic.html` is a redirect stub (noindex). |
| Title now | LLMeter: Anthropic S-1 compute spend and revenue |
| H1 now (hidden) | AI finance: Anthropic S-1 compute spend and commitments |
| Description now | AI finance from public filings: Anthropic's S-1 of 2026-10-26 with revenue growth, compute spending and commitments, charted and sourced. Read the numbers. |
| Primary keywords | Anthropic S-1; Anthropic revenue; Anthropic compute spending |
| Secondary keywords | Anthropic S-1 analysis; Anthropic compute commitments; Anthropic revenue growth chart; Anthropic cost of revenue |
| Competes with | SEC EDGAR filing itself; news coverage (Reuters, Bloomberg, The Information) and investor blogs *(my guess)*; Wikipedia and Crunchbase for company facts *(my guess)* |
| Win chance | Low for the generic "Anthropic S-1"; Medium for chart-led queries about its compute spend. |

### 9. Finance > Anthropic IPO (`ipo.html`)

| Field | Value |
|---|---|
| About | 980 million shares at $83; holder groups tiered by when shares can be sold, from now to November 2027. Lock-up schedule. |
| Title now | LLMeter: Anthropic IPO, who can sell and when |
| H1 now (hidden) | Anthropic IPO: who holds the shares and when they can sell |
| Description now | Anthropic IPO: 980 million shares at $83, and holder groups tiered by when their shares can be sold, from now to November 2027. See the lock-up schedule. |
| Primary keywords | Anthropic IPO lock-up; Anthropic lock-up expiration; Anthropic IPO shares |
| Secondary keywords | Anthropic IPO price $83; who owns Anthropic stock; when can insiders sell ANT; Anthropic lock-up schedule |
| Competes with | IPO calendar and data sites (Renaissance Capital, IPOScoop, Nasdaq pages) *(my guess)*; Yahoo Finance and Google Finance quote pages for ANT *(my guess)*; news coverage *(my guess)* |
| Win chance | Low to Medium. Time-sensitive; a clear lock-up timeline may earn links while the topic is fresh. |

### 10. Economy > GDP (`economy.html#gdp`)

| Field | Value |
|---|---|
| About | What AI replacing office work would mean for US GDP, with wage-share estimates. |
| Title now | LLMeter: AI economy, impact on GDP and software (shared with the Software tab) |
| H1 now (hidden) | AI economy: impact on GDP and software |
| Description now | AI economy: what AI replacing office work would mean for US GDP, and what it costs to run coding agents on GB300 racks. Explore the estimates. |
| Primary keywords | AI impact on GDP; AI replacing office jobs GDP |
| Secondary keywords | AI wages share of GDP; white-collar work AI economic impact; coding agent cost vs salary |
| Competes with | Goldman Sachs, McKinsey and Brookings reports; Federal Reserve and IMF notes; news explainers *(all my guess)* |
| Win chance | Low. Large institutions own the head terms. |

### 11. Economy > Software (`economy.html#software`)

| Field | Value |
|---|---|
| About | Software-side economics: what it costs to run coding agents on GB300 racks compared with the work they replace. |
| Title / H1 / description | Same as GDP tab (one URL, two hash tabs; hashes are not separate pages for search engines). |
| Primary keywords | cost of running coding agents; AI coding agent cost vs developer salary |
| Secondary keywords | GB300 rack cost per agent; software engineer cost vs AI; AI impact on software industry |
| Competes with | Vendor pricing pages (Claude Code, Cursor, GitHub Copilot); analyst posts on developer productivity *(my guess)* |
| Win chance | Medium for the unusual rack-cost framing. Consider whether the two tabs need separate URLs to rank for separate phrases. |

### 12. Economy > Jobs (`jobs.html`)

| Field | Value |
|---|---|
| About | US companies worth over $1 trillion ranked by employees per $1 billion of market value, with revenue, margin and profit per employee. |
| Title now | LLMeter: trillion-dollar companies, jobs per $1B |
| H1 now (hidden) | Trillion-dollar companies ranked by jobs per dollar of market value |
| Description now | US companies worth over $1 trillion ranked by employees per $1 billion of market value, with revenue, margin and profit per employee. See who employs the most. |
| Primary keywords | trillion dollar companies employees; employees per market cap |
| Secondary keywords | revenue per employee trillion dollar companies; market cap per employee; how many people work at Nvidia/Apple/Google; profit per employee |
| Competes with | companiesmarketcap.com; macrotrends.net; stockanalysis.com (the data source itself) *(all my guess)* |
| Win chance | Medium. Employees per $1B of market value is an uncommon metric, but nobody searches it by name yet. |

### 13. Research > Speed and Quality (`techniques.html`, sub-tabs `#speed` and `#quality`)

| Field | Value |
|---|---|
| About | LLM techniques ranked by measured effect: speculative decoding, quantization, caching, reasoning, agent harness, distillation. Speed tab and Quality tab. |
| Title now | LLMeter: LLM techniques ranked by speed and quality |
| H1 now (hidden) | LLM techniques ranked by measured effect on speed and quality |
| Description now | What makes LLMs faster and better, ranked by measured effect: speculative decoding, quantization, caching, reasoning, agent harness and distillation. |
| Primary keywords (Speed) | how to make LLM inference faster; LLM inference optimization techniques |
| Primary keywords (Quality) | how to improve LLM output quality; LLM techniques that improve accuracy |
| Secondary keywords | speculative decoding speedup; prompt caching savings; quantization speedup; distillation quality gain; agent harness effect on coding score |
| Competes with | Hugging Face and NVIDIA technical blogs; vLLM, llama.cpp docs; survey-style blog posts *(all my guess)* |
| Win chance | Low for broad phrases (high-authority sources); Medium for "ranked by percent effect" comparisons. |

### 14. Research > Horizon (`horizon.html`; `intelligence.html` is a redirect stub)

| Field | Value |
|---|---|
| About | How long frontier models can work on their own: METR time horizons and how success falls from 50% to 100% reliability on longer tasks. |
| Title now | LLMeter: AI time horizons, METR task length |
| H1 now (visible) | How much expert work can a model do on its own? |
| Description now | How long frontier AI models can work on their own: METR time horizons and how success falls from 50% to 100% reliability as tasks get longer. Track the growth. |
| Primary keywords | METR time horizon; AI time horizon chart |
| Secondary keywords | AI task length doubling time; how long can AI work autonomously; 50% vs 80% time horizon; METR task length benchmark |
| Competes with | METR's own site and papers; Epoch AI; LessWrong and news explainers *(all my guess)* |
| Win chance | Low. METR owns its name. Aim at plain-language phrases ("how long can AI work on its own"). |

### 15. Sources (`sources.html`)

| Field | Value |
|---|---|
| About | Every source behind LLMeter (model cards, benchmarks, leaderboards, filings) with the pages and datasets that use each. |
| Title now | LLMeter: sources and data behind every page |
| H1 now (visible) | Where our sources get their information |
| Description now | Every source behind LLMeter: model cards, benchmarks, leaderboards and filings, with the pages and datasets that use each one. Browse the source graph. |
| Primary keywords | LLMeter sources; LLMeter methodology |
| Secondary keywords | LLM benchmark data sources; where LLM benchmark numbers come from |
| Competes with | Not a ranking page. Its job is trust (and citation by AI answer engines), not traffic. |
| Win chance | n/a |

### Not indexed

- `404.html` (noindex), `anthropic.html` (redirect to Finance, noindex), `intelligence.html` (redirect to Horizon, noindex).

## Observations

1. **Strongest chances**: Rack, Runs and Fit. Competitors in this space are narrow pages and small dashboards, and LLMeter has measured numbers of its own.
2. **Weakest chances**: Cloud > All and the Finance/Economy pages, where the head terms belong to Artificial Analysis, LLM Stats, institutions and news.
3. **Hash tabs share one URL.** Index (Top/All), Economy (GDP/Software), Techniques (Speed/Quality) and Finance each serve all their tabs from one URL, so they share one title and one description. If different keywords matter for each tab, they would need separate pages (not part of this doc).
4. **No competitor was measured for rank or traffic.** The research says Ahrefs and Similarweb failed to connect and search was a single US run. Verify with Search Console (issue #119) before betting on any keyword.
5. The research's other gaps (static HTML tables, FAQ, methodology notes, llms.txt, Dataset JSON-LD) are tracked in issues #111 to #121 and are not repeated here.

## Sources

- `scripts/apply-seo.py` and `docs/*.html` on main (titles, H1s, descriptions).
- `docs/assets/nav.js` (menu structure and sub-tabs).
- Issues #108 (SEO audit), #110 to #121 (SEO improvements).
- `seo/competitor-seo-report-2026-11-30.md` in project files (competitor research, 2026-11-30).
