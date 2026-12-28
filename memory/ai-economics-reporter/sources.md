---
name: sources
description: Source performance notes — updated 2026-09-21
metadata:
  type: reference
---

## Update 2026-12-28
SF Fed EERN listing redates reposts; verify originals. BEA release pages fetch fine. TIKR/24-7 WS via Yahoo useful relays (secondary).


## Update 2026-12-21
- Query "AI economy news this week jobs productivity economists December 2026" again best discovery. WebFetch worked on anthropic.com, ecb.europa.eu, piie.com, fortune.com, finance.yahoo.com; NBER paper pages 403. Fortune/Yahoo are useful relays of paywalled WSJ/FT (label as secondary).

## Update 2026-12-14
- Extended query "AI economy news this week jobs productivity economists <month year>" plus event-specific queries (BLS revised productivity, FOMC date, Challenger month) all worked; WebFetch on bls.gov/news.release/prod2.nr0.htm works. LESSON: recall on big events (Anthropic IPO) failed for 3 cycles; each cycle run a direct "<company> IPO priced" query when a PENDING item is a major event.

## Update 2026-12-07
- Extended "AI economy news this week jobs productivity economists <month year>" again the only productive discovery path; a second extended query on the specific story (jobs report + data center) surfaced the BLS Nov figures. Standard searches returned 2025 material. Fortune/Goldman AI Adoption Tracker is a recurring Tier 2 item. No WebFetch this run.

## Update 2026-11-30
- Standard-mode searches again returned 2025 material. The extended-mode "AI economy news this week jobs productivity economists <month year>" query surfaced the only in-window items (LSE, CFR, Irish Times), but some claims it summarised could not be confirmed by follow-up searches, so verify before citing. No WebFetch tool this run.

## Update 2026-11-16
- Verifying an aggregator's extraordinary claim via SEC EDGAR (WebSearch "<company> 8-K <event> <date>" then WebFetch the sec.gov URL) worked: the Huang resignation looked implausible but was real. Standard search alone said "no reports", so don't dismiss aggregator claims; check the filing. BLS CPI archive URL pattern cpi_MMDDYYYY.htm works. Newsletters (Neuron, Neo Reports) are good discovery but carry unverified claims (Barr speech, Fed 87%). /tmp writes are blocked in this sandbox; scratch scripts must go in the repo and rm needs approval.

## Update 2026-11-09
- Direct WebFetch of bls.gov/news.release/archives/<prod2|empsit>_MMDDYYYY.htm works and is the best verification path (URL pattern from search results). Extended-mode "AI economy news this week <month year>" again found the key in-window stories. Washington Times 403. sec-api.io and deeplearning.ai useful for S-1 reads. Challenger primary PDF not located: try challengergray.com/wp-content/uploads/2026/11/Challenger-Report-October-2026.pdf. NBER search recall poor.

## Update 2026-10-26
- Axios Markets and ING Think surfaced in-window market items when general searches failed; CNN returns HTTP 451 to WebFetch; FT is paywalled (use secondaries, label them). The extended-mode query "AI economy news this week <date>" was the only one that found the Warsh speech (missed by the 10-19 report). Run it every cycle.

## Update 2026-09-21
- NBER conference pages (e.g. "Economics of Artificial Intelligence, Fall 2026") are a good discovery channel for papers being actively discussed/discussed-live, not just new working-paper numbers — surfaces discussant reception (e.g. Avi Goldfarb on Brynjolfsson-Hitzig) that a plain NBER working-paper search misses. Worth checking each cycle during conference season (spring/fall).
- NBER PDF working papers reliably fail WebFetch/article-summarizer (binary/compressed stream, not text-extractable) — go straight to a second WebSearch for the abstract/findings (search the working-paper number + "abstract findings") rather than dispatching article-summarizer to the PDF URL; the NBER HTML paper landing page (nber.org/papers/wXXXXX) sometimes also fails to fetch, but a targeted WebSearch on the paper number reliably surfaces abstract-level content from secondary discussion (SSRN, Altiorem, X/econ-twitter) even when the primary PDF doesn't render.
- Census Bureau BTOS (census.gov/library/stories or /newsroom/press-releases) is a valuable Tier-1 addition to the source list going forward — it's the only randomly-sampled (not executive-survey) national AI-adoption instrument tracked. Check for updated releases each cycle now that it's in the baseline.
- Watch for year-confusion in WebSearch results on recirculating quotes (e.g. Powell's "fairly highly valued" was Sept 2025, kept surfacing in "September 2026" queries) — always check the article's actual dateline, not just query-year matching.
- FactSet Insight (insight.factset.com) is a decent Tier 2/3 source for hyperscaler capex-to-cash-flow aggregation across companies — better than chasing each hyperscaler's individual guidance number separately.

## Delivered well this cycle
- Direct WebSearch for primary press releases (e.g. `"NVIDIA" second quarter fiscal 2027 financial results press release`) resolved conflicting secondary-aggregator figures reliably — go straight to the company's own newsroom/investor-relations naming convention when aggregators disagree, rather than trying more aggregator queries.
- BLS-specific searches ("BLS database occupations AI exposure 2026 release", "BLS jobs report August 2026") surfaced genuinely primary, dated releases directly — BLS remains the most reliable Tier-1 channel in this report's source list.
- Challenger's own site (wp-content/uploads/YYYY/MM/ URL pattern) is a reliable way to spot-check whether a "Challenger Report" search hit is the current month's primary PDF or a recycled older one — check the URL path date, not just the article date.

## Underperformed / need better queries next cycle
- article-summarizer hit 403 on CNBC this cycle (in addition to prior 403s on Dataconomy, Washington Post, Bloomberg) — CNBC earnings-live-blog pages appear to be bot-blocked. For earnings data, go directly to the company's newsroom/IR press release via WebSearch rather than dispatching article-summarizer to CNBC.
- Named-economist searches (Autor, Restrepo, Syverson, Rock, Brynjolfsson + "2026") continue to surface mostly already-covered or older work — confirmed structurally quiet channel across 3+ cycles now. Recommend checking monthly rather than every cycle going forward to conserve budget.
- BofA Global Fund Manager Survey results are scattered across many secondary aggregators (Seeking Alpha, Investing.com, Trustnet, Fortune) reporting different months' data under similar headlines — always check the article's stated survey period (e.g., "conducted July 2-9") against the publish date before citing, since old FMS results get recycled in later coverage.
