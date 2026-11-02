---
name: source-quality
description: Which sources produced real signal vs. generic SEO/content-marketing noise during production-ai-eng research, to speed up future search passes
metadata:
  type: reference
---

## High-signal sources (went straight to primary/dated news)
- **Official vendor/gov press releases** — nist.gov, consilium.europa.eu (EU Council), deepmind.google/blog, docs.aws.amazon.com/wellarchitected, openai.com/index, microsoft.com/security/blog. Always try to find the primary source page directly rather than aggregator coverage — dates and specifics are far more reliable.
- **Cursor's engineering blog** (cursor.com/blog) — publishes real research with hard numbers (e.g. reward-hacking %s), not marketing copy. Worth checking every cycle.
- **SemiAnalysis newsletter** (newsletter.semianalysis.com) — consistently has hard enterprise cost data (token counts, budget ranges, margins). Best cost-engineering source found.
- **LangSmith/LangChain changelog** (docs.langchain.com/langsmith/changelog) — dated, specific, ships fast (multiple entries per week). Good weekly-ish check.
- **Cloud Security Alliance research notes** (labs.cloudsecurityalliance.org) — good secondary analysis layer on top of NIST/primary security research.

## Low-signal / mostly noise
- Generic WebSearch queries like "LLM evals framework release 2026" or "AI guardrails 2026" return overwhelmingly SEO/content-marketing "2026 guide" pages (getmaxim.ai, various dev.to/medium posts, "Best X in 2026" comparison sites) with no real dates or news — these are evergreen content, not news. Don't waste search budget re-running broad "X 2026" queries; go straight to named-source + date-bounded queries instead (e.g. "site:cursor.com/blog" style, or "[company] blog July 2026").
- Hamel Husain / Chip Huyen / Eugene Yan personal blogs are excellent for applied practice *content* but publish infrequently — don't expect a hit every 2-week cycle. Eugene Yan's "Patterns for Building Cybersecurity Evals" (2026-06-21) was the one relevant hit this cycle, just outside window.
- ThoughtWorks Technology Radar publishes only ~2x/year (last relevant: Vol 34, April 2026) — check its publish cadence before searching for it every cycle; it will rarely have fresh material in a 2-week window.

## Update [2026-08-10 cycle]
- **aisi.gov.uk/blog is now a high-signal primary source** — the UK AI Security Institute publishes dated, detailed incident reports directly (e.g. the 2026-08-04 eval-containment-failure report), not just benchmark papers. Add to the guardrails/safety primary-tier check each cycle going forward, alongside NIST/DeepMind/OpenAI/Anthropic blogs.
- **openai.com/index/* URLs returned 403 Forbidden to our article-summarizer fetcher three times this cycle** (including a real, currently-live post about the Astra pause and the AISI response). Likely a bot-blocking/rate-limit issue rather than the pages not existing — WebSearch could still surface snippets from these URLs. Next cycle: try fetching via WebFetch directly instead of the article-summarizer agent, or search for syndicated/secondary coverage (TechCrunch, Axios) as a fallback when openai.com 403s.
- **Bloomberg paywalls hard** — no snippet fallback available even via WebSearch AI-summary for a bloomberg.com URL this cycle. Go straight to Axios/TechCrunch/Simon Willison for the same story instead of spending a fetch attempt on Bloomberg.
- **WebSearch AI-summaries can surface genuinely old news without a clear year** — a query about "OpenAI Anthropic joint alignment evaluation" returned the 2025-08-27 pilot cross-lab eval with no year in the initial summary; a follow-up search confirmed the year. Always sanity-check "does this event's year match the search query's intended year" before citing, not just the month/day.

## Update [2026-09-21 cycle]
- **openai.com/index/* worked fine this cycle** via WebSearch snippet (model-misalignment-reporting-framework page) — the multi-cycle 403 pattern isn't universal; still try direct WebFetch/article-summarizer first, fall back to secondary (MarkTechPost, Axios, implicator.ai) only if it fails.
- **CNBC and Axios both 403'd the article-summarizer this cycle** (cnbc.com, axios.com) — NBC News and implicator.ai worked for the same stories. When CNBC/Axios 403s, try nbcnews.com, marktechpost.com, or implicator.ai as fallbacks before giving up.
- **Two separate WebSearch-surfaced articles turned out to be stale/out-of-window with no obvious year in the summary**: CSIS's "Out of Bounds" piece (actually 2026-08-24, not this cycle) and a CSA note on NIST SP 800-53 AI-agent overlays (actually 2026-03-30, six months stale). Both required a direct article-summarizer fetch to catch. Keep verifying any date-sensitive policy/analysis piece directly before citing — this is now a recurring failure mode of WebSearch's AI-summary layer, not a one-off.
- **inferencex.semianalysis.com and newsletter.semianalysis.com don't surface individual dated posts well via WebFetch** — both returned only homepage/nav/testimonial content, not article bodies. Need a direct post URL (e.g. from a WebSearch result linking straight to a newsletter.semianalysis.com/p/... slug) rather than fetching the index page.

## Update [2026-09-28 cycle]
- **alignment.openai.com (distinct subdomain from openai.com/index) fetched fine via article-summarizer** for OpenAI's misalignment incident reports — try this subdomain directly when openai.com/index 403s.
- **axios.com 403'd article-summarizer again** (3rd+ time) — go straight to secondary wire coverage (Tom's Hardware, Yahoo Tech, Korean wires asiae.co.kr/news.sbs.co.kr) for Axios scoops; Tom's Hardware itself also failed to render article body on fetch (JS-rendered), only WebSearch AI-summary worked for it — for paywalled/JS-heavy sites, trust the WebSearch summary over a failed fetch rather than giving up.

## Search strategy notes for next cycle
- Named-entity + month/year queries (e.g. "Anthropic blog July 2026 agent safety") outperform generic topic queries for finding dated news.
- arXiv paper IDs encode YYMM (e.g. 2606.xxxxx = June 2026) — useful for quickly filtering in-window research without opening every paper.
- AInews/smol.ai (news.smol.ai) daily issues are a good one-stop aggregator for what broke through in a given week — worth checking issue-by-issue rather than searching generically.

## Update [2026-07-13 cycle, 2-day window]
- **Hamel Husain's actual blog lives at parlance-labs.com/blog/posts/**, not hamel.dev directly (hamel.dev links out to it). WebFetch on the bare hamel.dev/blog/posts/<slug>/ path 404s — fetch the parlance-labs.com/blog/ index first to get the exact post URL, then fetch that.
- **WebSearch's AI-generated summary answers can drift dates by months** — one query returned "Anthropic acquires Humanloop ~2 weeks before 2026-07-13" when the real event was 2025-08-13 (11 months off). Always verify any date-sensitive claim from a WebSearch summary against a primary source or a second independent search before citing it in a report. This is a bigger risk than the known SEO-padding trap — it's a false negative risk (missing this check could have caused a fabricated-looking entry to ship).
- **Forbes Council posts (forbes.com/councils/forbestechcouncil/)** are contributor op-eds, not Forbes staff reporting — treat as opinion/analysis, tag `opinion`, but they're a decent way to surface a vendor's own research (e.g. DTEX's) that hasn't otherwise broken through. Check who the author is and what company they're from; the "source" is really the company research they're citing.
- **docs.langchain.com/langsmith/changelog fetch results can be inconsistent between a direct WebFetch and a WebSearch AI-summary of the same page** — WebFetch of the actual page said no entries existed in a given date range while a WebSearch summary for the same query listed several. Trust the direct WebFetch of the primary page over a WebSearch AI-summary when they conflict.
- **Good in-window hits this cycle, worth rechecking early next time:** parlance-labs.com/blog (Hamel), openai.com/index (launch/incident posts), forbes.com/councils/forbestechcouncil (op-ed surfacing vendor research), dtex.ai/resources (i³ threat advisories — a security vendor worth adding to the guardrails/HITL beat alongside CSA).
- **Confirmed low-signal again:** generic "AI agent guardrails/observability July 2026" WebSearch queries still return almost entirely SEO "20XX guide" content (atlan.com, montecarlo.ai, braintrust.dev/articles/* comparison pages, aimultiple.com) — continue to skip and go straight to named-source queries.

## Update [2026-11-02]
- news.smol.ai now 301s to latent.space/news/ (issues list fetchable, headlines only). Simon Willison home page is the best single weekly sweep: it surfaced 5 of 6 entries. WebSearch for generic "this week" queries returned only stale SEO content again.

## Update [2026-10-12]
- WebFetch on simonwillison.net home, aisi.gov.uk/blog, hamel.dev, docs.langchain.com/langsmith/changelog returned dated, usable lists - fetch these directly first; generic WebSearch is SEO noise. news.smol.ai index still stale (~09-10).
