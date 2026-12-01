# LLMeter

LLMeter collects data about large language models (LLMs) from public sources and uses it to measure how LLMs progress over time, and which factors contribute to that progress.

> **Status:** early stage. This repository is just getting started (it was previously named **AIMeter**). The sections below describe the goals and planned scope; they will be filled in with concrete code and data as the project grows.

## Goals

- **Collect** structured data about LLMs from public sources.
- **Measure** model progress over time on comparable metrics.
- **Explain** progress by relating it to contributing factors (scale, data, compute, architecture, and so on).

## What we track

For each model, LLMeter aims to record:

| Category | Examples |
| --- | --- |
| Identity | Name, developer, release date, version, open vs. closed weights |
| Scale | Parameter count, training tokens, training compute (FLOPs) |
| Architecture | Dense vs. mixture-of-experts, context length, modalities |
| Performance | Benchmark scores (e.g. MMLU, GPQA, SWE-bench), leaderboard ratings |
| Cost and access | API pricing, availability, license |

## Data sources

Only publicly available sources are used, such as:

- Model cards, technical reports and papers
- Official announcements and documentation from model developers
- Public benchmarks and leaderboards
- Open datasets and trackers that compile model information

Every data point should keep a reference to where it came from, so results can be checked and reproduced.

## How it works

```
public source  ->  analysis (written up from a chat)  ->  article  ->  web page update
```

1. **Source**: a public source about LLMs is found and added to the resources list.
2. **Analysis**: the source is analysed in a chat, and the result is saved as an article on one aspect of LLM progress (for example compute, data, cost or benchmarks).
3. **Publish**: the article is added to the website, which updates the public page.

## Project structure

The planned layout of the repository:

| Path | What it holds |
| --- | --- |
| `RESOURCES.md` | The list of all public sources used, each with a link and a short note |
| `SOURCE_GRAPH.md` | Graph of where those sources get their information, up to 5 levels deep (data in `data/source-graph.json`) |
| `articles/` | Analysis articles, one Markdown file per topic or finding |
| `sources/` | Saved copies of source text that could not be fetched by link, exactly as read |
| `prompts/` | The prompts Max wrote in the chat behind an article, saved as typed, one file per article |
| `docs/` | The public website, published with GitHub Pages |
| `data/` | Structured data collected about models, and the results of our own local runs (`data/local-runtime-results.csv`) |
| `scripts/` | Helper scripts. `scripts/build_models.py` builds `data/models.csv`, the single list of models and tiers (see [data/models.md](data/models.md)). `scripts/run_local_suite.py` runs the local coding suite against one model in LM Studio or TensorFold |
| `tasks/` | Frozen test suites for running local models ourselves. `tasks/local-coding-v1` is ten coding tasks with hidden tests and a grader |

## Website

The project's findings are published as a public website on GitHub Pages, built from the `docs/` folder. Each new article becomes a page on the site, so the website always reflects the latest analysis. The [source graph page](docs/sources.html) draws `data/source-graph.json` as an interactive graph, levels 0 to 3 by default.

The site is served from the custom domain (`docs/CNAME`) at https://llmeter.fyi/.

## Contributing

Ideas, data sources and corrections are welcome. Add new sources to `RESOURCES.md`, put analysis in `articles/`, and include a source link for any data you add.

### Build the production site (pre-render) and test it locally

`main` is the development version: pages in `docs/` load their CSV data with JavaScript in the browser. The production site (`pages-prod`, llmeter.fyi) is built from `docs/` by `scripts/build-prod.sh`, which first **pre-renders** every page (`scripts/prerender.mjs`): it opens each page in headless Chromium, waits for the data, and saves the finished HTML, so the tables, chart text and tab contents are already in the markup for search engines. The scripts stay in the page and still enhance charts, tabs and filters. The build fails if a page still shows "Loading", has a script error or a data 404, or (with verification on) if its script changes the pre-rendered content when it runs again.

```bash
npm install --no-save playwright@1.48.2 pixelmatch@5.3.0 pngjs@7.0.0   # once
npx playwright install chromium                                          # once
scripts/sync-site-data.sh                                                # data/ -> docs/data/
PRERENDER_VERIFY=1 scripts/build-prod.sh docs _prod local                # build into _prod/
python3 -m http.server 8000 --directory _prod                            # open http://localhost:8000
curl -s http://localhost:8000/rack.html | grep -c '<td'                  # a crawler sees table cells
node scripts/prerender-visual-check.mjs docs _prod visual-report        # pixel diff dev vs pre-rendered
```

`PRERENDER=0` skips the pre-render (plain copy). Rules for page scripts: a script must rebuild its output from scratch (clear a container before filling it), because on a pre-rendered page the content is already there. Every pull request that changes `docs/` or these scripts runs the **Pre-render visual check** workflow, which fails if any page or tab looks different after pre-rendering.

### Previewing a pull request

Every pull request runs the **PR preview** workflow (`.github/workflows/pr-preview.yml`). The **Publish site to pages-prod** workflow (`.github/workflows/publish-prod.yml`) builds the site into the `pages-prod` branch, which GitHub Pages serves at llmeter.fyi, publishes every open PR under `/pr/<number>/` there and posts one comment on the PR with those live preview links. The PR preview workflow attaches desktop and phone screenshots of each page to the workflow run, and warns if `docs/data` was not synced from `data/`. The live site is only published from `main`.
