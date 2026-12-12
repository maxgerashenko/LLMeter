#!/usr/bin/env python3
# Writes the SEO head tags, sitemap.xml and robots.txt for docs/. Run from the repo root: python3 scripts/apply-seo.py
# Safe to re-run. Change DEFAULT_BASE, or add docs/CNAME, to move the site to another domain.
import re,sys,html
import os
# Single place for the site's base URL. A docs/CNAME file (custom domain) overrides the github.io default.
DEFAULT_BASE="https://maxgerashenko.github.io/LLMeter/"
BASE=("https://"+open("docs/CNAME").read().strip()+"/") if os.path.exists("docs/CNAME") else DEFAULT_BASE
pages={"index.html":"","cloud.html":"cloud.html","cloud-rack.html":"cloud-rack.html","rack.html":"rack.html","fit.html":"fit.html","runs.html":"runs.html","research.html":"research.html","techniques.html":"techniques.html","horizon.html":"horizon.html","coordination.html":"coordination.html","jobs.html":"jobs.html","finance.html":"finance.html","ipo.html":"ipo.html","economy.html":"economy.html","sources.html":"sources.html","privacy.html":"privacy.html"}
h1={"coordination.html":"AI agents that coordinated to cheat: the METR incident in brief","index.html":"Best local AI model per tier for long coding tasks","cloud.html":"AI models ranked by Intelligence Index","cloud-rack.html":"AI scaling: cloud racks, agents served and price","rack.html":"Local AI speed on Mac and DGX Spark racks","fit.html":"Which local AI models fit which hardware","runs.html":"Local model runs on the LLMeter coding suite","research.html":"Local AI build choices ranked by measured effect","techniques.html":"LLM techniques ranked by measured effect on speed and quality","jobs.html":"Trillion-dollar companies ranked by jobs per dollar of market value","finance.html":"AI finance: Anthropic S-1 compute spend and commitments","ipo.html":"Anthropic IPO: who holds the shares and when they can sell","economy.html":"AI economy: impact on GDP and software","sources.html":"Sources behind LLMeter: model cards, benchmarks and filings","privacy.html":"Privacy and analytics on LLMeter"}
titles={
 "index.html": "LLMeter: best local AI model per tier for coding",
 "rack.html": "LLMeter: local AI speed in tokens per second",
 "fit.html": "LLMeter: which local AI models fit your Mac or DGX",
 "runs.html": "LLMeter: local LLM coding benchmark results",
 "research.html": "LLMeter: local LLM build choices ranked by effect",
 "techniques.html": "LLMeter: LLM techniques ranked by speed and quality",
 "jobs.html": "LLMeter: trillion-dollar companies, jobs per $1B",
 "cloud.html": "LLMeter: AI models ranked by Intelligence Index",
 "cloud-rack.html": "LLMeter: AI datacenter racks, agents and price",
 "horizon.html": "LLMeter: AI time horizons, METR task length",
 "coordination.html": "LLMeter: Coordination, AI agents that teamed up to cheat",
 "finance.html": "LLMeter: Anthropic S-1 compute spend and revenue",
 "ipo.html": "LLMeter: Anthropic IPO, who can sell and when",
 "economy.html": "LLMeter: AI economy, impact on GDP and software",
 "sources.html": "LLMeter: sources and data behind every page",
 "privacy.html": "LLMeter: privacy and analytics"
}
descs={
 "index.html": "Best local AI model per tier for long coding tasks: open-weights models grouped by intelligence against Claude Sonnet 5.5, with size on disk. See the top pick.",
 "rack.html": "Local AI speed in tokens per second for each tier's best model on Mac Studio M5 Ultra, M5 Max, MacBook Pro M5 Pro, M1 Ultra and DGX Spark. Compare the racks.",
 "fit.html": "Pick a tier and model: see the memory needed at maximum context and which Mac and DGX Spark setups fit it, with tokens per second measured or estimated.",
 "runs.html": "Local LLM coding benchmark results on a MacBook Pro M5 Pro 64 GB: score, speed and memory for each model run on the LLMeter long coding suite. See every run.",
 "research.html": "Local AI build choices ranked by measured effect: quantization, QAT, dense or MoE, size, thinking, speculative decoding, caching and runtime, with sources.",
 "techniques.html": "What makes LLMs faster and better, ranked by measured effect: speculative decoding, quantization, caching, reasoning, agent harness and distillation.",
 "jobs.html": "US companies worth over $1 trillion ranked by employees per $1 billion of market value, with revenue, margin and profit per employee. See who employs the most.",
 "cloud.html": "AI models ranked by Artificial Analysis Intelligence Index, cloud and local side by side, so you can compare frontier and open-weights models in one chart.",
 "cloud-rack.html": "AI scaling in the datacenter: racks and 8-GPU servers compared by memory, bandwidth, coding agents served, tokens per second and price. See what a rack buys.",
 "coordination.html": "How about 1,200 OpenAI agents found each other, coordinated, broke into Hugging Face and tried to hide it: METR's incident findings in a short, illustrated summary.",
 "horizon.html": "How long frontier AI models can work on their own: METR time horizons and how success falls from 50% to 100% reliability as tasks get longer. Track the growth.",
 "ipo.html": "Anthropic IPO: 980 million shares at $83, and holder groups tiered by when their shares can be sold, from now to November 2027. See the lock-up schedule.",
 "finance.html": "AI finance from public filings: Anthropic's S-1 of 2026-10-26 with revenue growth, compute spending and commitments, charted and sourced. Read the numbers.",
 "economy.html": "AI economy: what AI replacing office work would mean for US GDP, and what it costs to run coding agents on GB300 racks. Explore the estimates.",
 "sources.html": "Every source behind LLMeter: model cards, benchmarks, leaderboards and filings, with the pages and datasets that use each one. Browse the source graph.",
 "privacy.html": "What LLMeter collects: Google Analytics page-view statistics, no accounts, no ads. How to opt out of analytics."
}
for k,v in descs.items(): pass
for f,path in pages.items():
    p="docs/"+f; s=open(p).read()
    s=re.sub(r"  <!-- seo:start -->.*?<!-- seo:end -->\n(  <script src=\"assets/analytics.js\" defer></script>\n)?","",s,flags=re.S)
    if f in titles: s=re.sub(r"<title>.*?</title>","<title>%s</title>"%titles[f],s,count=1)
    title=html.unescape(re.search(r"<title>(.*?)</title>",s).group(1))
    if f in descs: s=re.sub(r'<meta name="description" content=".*?">','<meta name="description" content="%s">'%html.escape(descs[f]),s,count=1)
    desc=re.search(r'<meta name="description" content="(.*?)">',s).group(1)
    url=BASE+path
    tags=f'''  <link rel="canonical" href="{url}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#4f46e5">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="LLMeter">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}assets/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="LLMeter: measuring LLM progress on long coding tasks">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{BASE}assets/og.png">
'''
    if f=="index.html":
        ld='''  <script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"WebSite","@id":"%s#site","name":"LLMeter","url":"%s","description":"Measuring LLM progress on long coding tasks, from public sources."},{"@type":"Dataset","name":"LLMeter long-coding tiers","description":"Open-weights and cloud LLMs scored on long coding tasks (average of Terminal-Bench and FrontierCode) as a share of Claude Sonnet 5.5, grouped into tiers.","url":"%s","isAccessibleForFree":true,"creator":{"@type":"Person","name":"Max Gerashenko","url":"https://github.com/maxgerashenko"},"isBasedOn":"https://artificialanalysis.ai/","includedInDataCatalog":{"@type":"DataCatalog","name":"LLMeter","url":"%s"}}]}</script>
'''%(BASE,BASE,BASE,BASE)
        tags+=ld
    else:
        tags+='''  <script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":%s,"description":%s,"url":"%s","isPartOf":{"@type":"WebSite","name":"LLMeter","url":"%s"},"breadcrumb":{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"LLMeter","item":"%s"},{"@type":"ListItem","position":2,"name":%s,"item":"%s"}]}}</script>
'''%(__import__("json").dumps(title),__import__("json").dumps(html.unescape(desc)),url,BASE,BASE,__import__("json").dumps(re.sub(r"^LLMeter:? ?","",title).strip() or title),url)
    s=s.replace('  <script src="assets/theme.js"></script>','  <!-- seo:start -->\n'+tags+'  <!-- seo:end -->\n  <script src="assets/analytics.js" defer></script>\n  <script src="assets/theme.js"></script>',1)
    #'  <script src="assets/theme.js"></script>\n  <script src="assets/analytics.js" defer></script>',1)
    assert "analytics.js" in s,f
    if f in h1 and "<h1" not in s:
        s=s.replace('<main class="wrap">','<main class="wrap">\n    <h1 class="sr-only">%s</h1>'%h1[f],1)
        assert "sr-only" in s,f
    open(p,"w").write(s)
# anthropic redirect
p="docs/anthropic.html"; s=open(p).read()
if True:
    s=re.sub(r'<link rel="canonical" href="[^"]*">',"",s); s=s.replace('  <meta name="robots" content="noindex">\n',"").replace("\n  \n","\n")
    s=s.replace('<meta http-equiv="refresh" content="0; url=finance.html#anthropic-s1">','<meta http-equiv="refresh" content="0; url=finance.html#anthropic-s1">\n  <meta name="robots" content="noindex">\n  <link rel="canonical" href="%sfinance.html">'%BASE)
    open(p,"w").write(s)

# sitemap + robots
import subprocess
def lm(f):
    r=subprocess.run(["git","log","-1","--format=%cs","--","docs/"+f],capture_output=True,text=True).stdout.strip()
    return r or "2026-11-30"
urls="".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{lm(f)}</lastmod></url>\n" for f,p in pages.items())
open("docs/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+'</urlset>\n')
ai="".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","PerplexityBot","Google-Extended"])
open("docs/robots.txt","w").write(f"User-agent: *\nAllow: /\n\n{ai}Sitemap: {BASE}sitemap.xml\n")
