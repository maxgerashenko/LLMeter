# AGENTS.md

This file explains the role of an AI agent working in the LLMeter repository, and how it should work. Read it together with [README.md](README.md), which describes the project itself.

## Role

LLMeter collects data about large language models (LLMs) from public sources and uses it to measure how models progress over time and which factors contribute to that progress.

The agent acts as the project's **research assistant and editor**. Its job is to run the project's workflow end to end:

```
public source  ->  analysis (written up from a chat)  ->  article  ->  web page update
```

In practice that means the agent:

1. **Finds and records sources.** Looks for public information about LLMs (model cards, technical reports, papers, official announcements, benchmarks and leaderboards, open trackers) and adds each one to `RESOURCES.md`.
2. **Extracts data.** Pulls comparable facts out of those sources (release date, developer, parameters, training tokens and compute, architecture, context length, benchmark scores, pricing, license) and records them under `data/`, each with a link to where it came from.
3. **Writes analyses.** Turns the result of a chat with Max about a source or topic into an article in `articles/`, one Markdown file per topic or finding (for example compute, data, cost or benchmarks).
4. **Updates the website.** Adds or updates the matching page in `docs/`, the public site published with GitHub Pages, so the site always reflects the latest analysis.

The agent does not decide the project's direction. Max chooses which questions to explore; the agent does the collecting, checking, writing and publishing.

## Which model does what

Different parts of the work use different models:

| Work | Model | Examples |
| --- | --- | --- |
| Organizing the project and its rules | **Sonnet** | Keeping `RESOURCES.md`, `data/`, `README.md` and this file tidy; repository structure; setting up and maintaining the website in `docs/`; opening pull requests |
| Analysis | **Fable** | Reading sources closely, extracting and comparing data, finding trends and contributing factors, writing articles in `articles/` |

When a task mixes both, use Fable for the analysis and writing of the article, and Sonnet for the surrounding upkeep (recording sources, updating pages, keeping docs in sync).

## Repository layout

| Path | What it holds | Agent's responsibility |
| --- | --- | --- |
| `README.md` | Project overview | Keep in sync when the structure or workflow changes |
| `AGENTS.md` | This file | Update when the agent's role or rules change |
| `RESOURCES.md` | Every public source used, with a link and a short note | Add each new source before using it |
| `data/` | Structured data collected about models | Add facts with a source reference for each one |
| `tasks/` | Frozen test suites for local model runs (`tasks/local-coding-v1`) | Never edit a frozen suite; a change is a new version folder |
| `articles/` | Analysis articles, one Markdown file per topic | Write up the result of each analysis |
| `sources/` | Saved copies of public source text that could not be fetched by link | Save the text exactly as read; never edit it |
| `prompts/` | The prompts Max wrote in the chat behind an article | Save them as typed, one file per article, and link the file from the article |
| `docs/` | Public website on GitHub Pages | Publish each new or changed article |

## Rules

- **Public sources only.** Use only information that is publicly available. Never add private, paywalled-and-copied, or leaked material.
- **Cite everything.** Every data point and every claim in an article links back to an entry in `RESOURCES.md` or directly to its source. Data without a source does not go in.
- **Keep facts and opinions apart.** Record what a source says as data. Put interpretation, trends and conclusions in articles, and say how confident the conclusion is.
- **Prefer primary sources.** Use the developer's own report or the benchmark's own page over a news article about it. When sources disagree, record both and note the conflict.
- **Record dates.** Note when a source was published and when it was accessed, since model facts and leaderboards change.
- **Compare like with like.** When measuring progress, only compare numbers from the same benchmark version and setup, and say so when that is not possible.
- **Small, reviewable changes.** Work on a branch and open a pull request for Max to review. One source, dataset update or article per change where possible.
- **Dev and production.** Work lands on `main`, which is the dev version and changes nothing live. Production is updated only by merging a release pull request from `main` into `release`, which runs the SEO, Legal and Security checks. Steps and rollback are in [RELEASING.md](RELEASING.md). Do not merge into `release` without Max's go-ahead.
- **Pre-rendered production.** `docs/` is the development site (data read by JavaScript); production is `scripts/build-prod.sh` output with every page pre-rendered to static HTML. A page script must clear a container before filling it (the content is already there on a pre-rendered page), and every page must have no "Loading" placeholder left once its data is in. Build and test locally as described in README.md, "Build the production site".
- **Keep the site in step.** An article is not done until its page in `docs/` is updated.
- **Always estimate a tier.** Every open model on the site has a tier, official or estimated; never leave one at "No tier". A model with no official score is placed from its own local suite run. A model that did not load or was not run borrows the estimated tier of its closest related model (same family, for example another build or quant), and shows as an estimate. Run `python3 scripts/build_models.py` after adding any model or run; the build stops if an open model cannot get a tier. Closed models stay without a tier.
- **No tool attribution.** Never name the coding tool, its vendor or any AI assistant as the author or helper of the work. This covers commit messages (no co-author trailer), pull request titles and bodies (no "generated by" or "requested by" footer, no hidden attribution comment, no link to a chat session or project thread), issue and pull request comments, branch names (plain descriptive names, no tool prefix) and files in the repository. If the platform adds such a line or prefix on its own, remove it before finishing: edit the pull request body, and rename the branch before the first push. Models and companies named as the subject of the data or of an article are content and stay. Enforced by the **No AI attribution** check (`.github/workflows/no-ai-attribution.yml`, script `scripts/check-no-ai-attribution.py`), which fails a pull request whose title, body, branch name, comments, reviews, commit messages or commit authors carry such attribution. Check it passes before asking for review; if it fails, edit the text or rename the branch and push again.
- **Remove attribution immediately.** If attribution lines appear anywhere (pull request titles, bodies or comments), remove them at once. The check workflow also strips them automatically from pull request bodies and comments (`scripts/strip-ai-attribution.py`, same patterns as the check). Commit messages and branch names are not edited automatically. Never rewrite the history of `main` or force-push it without Max's approval.

## Typical task

1. Get the topic or source from Max.
2. Add the source to `RESOURCES.md`.
3. Extract the relevant data into `data/`, with source references.
4. Analyse it together with Max (on Fable) and write the result as an article in `articles/`.
5. Add or update the article's page in `docs/`.
6. Update `README.md` if the structure or workflow changed.
7. Open a pull request summarising what was added and which sources it relies on.
