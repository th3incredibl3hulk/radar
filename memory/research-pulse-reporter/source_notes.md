---
name: source-notes
description: Which sources/search strategies proved most/least valuable for finding landmark research — use to prioritize search effort each cycle
metadata:
  type: reference
---

## High value

- **Direct Anthropic searches by topic** ("Anthropic research blog September 2026", "Anthropic [specific capability] capabilities") reliably surface multiple distinct posts with exact dates — Anthropic remains the single most prolific and highest-signal technical publisher across both alignment.anthropic.com and anthropic.com/research. Check both URLs, and also search for specific named eval/report titles once a lead surfaces.
- **arXiv ID search via title/keyword once a candidate is known** (e.g. searching a distinctive project codename) reliably surfaces exact arXiv ID, abstract, and scale details — worked again this cycle for NCP-ArchPreview (found via a generic "Hugging Face trending papers" search first, then confirmed via direct title search).
- **Hugging Face trending papers search** ("Hugging Face daily papers trending <month> <year> <topic>") is consistently good for surfacing the single top trending paper of the week even without knowing its name in advance — this is how NCP-ArchPreview was found. Worth running early in each cycle as a discovery step, not just a confirmation step.
- **article-summarizer agent** worked cleanly this cycle for pulling structured facts (dates, scale numbers, methodology, caveats) out of a long Anthropic research page without ingesting the full page into the main context. Use it for any single "must get exact numbers right" source rather than relying on WebSearch snippets alone.
- **Direct researcher-name + "date" checks confirm negatives cheaply.** Checking Karpathy, LeCun/AMI Labs, and Sutskever/SSI directly each cost one search and confirmed "still nothing new" with specific supporting facts (Karpathy's last talk was April; LeWorldModel is still the March arXiv ID; SSI's only news is a partnership) — cheap enough to do every cycle rather than skipping the check.

## Low value / noisy

- **BAIR blog** — confirmed again this cycle: web search returns nothing newer than July 2026 (Adaptive Parallel Reasoning, May 8; Gradient-based Planning, April 20). Two cycles in a row with no in-window BAIR result via search. Consider trying a direct WebFetch of bair.berkeley.edu/blog/ instead of WebSearch next cycle, since search may simply be under-indexing it.
- **Generic "arXiv landmark paper <month> new architecture" queries** — confirmed again this cycle: mostly return stale survey/interpretability-overview pages from earlier in the year, not in-window results. Always pivot to a specific project/codename search instead.
- **Watch for date confusion in search-summarized results.** One search claimed LeCun's LeWorldModel paper was "introduced in early September 2026," but the actual arXiv ID (2603.19312) submission-numbers to March 2026 — the September reference was likely a conference presentation or v2 update, not a new result. Always cross-check the arXiv ID's month prefix against the claimed publication date before treating something as in-window.
- **"Recent" framing in search snippets can mean weeks-old, not days-old.** The Anthropic protein-design/analytical-chemistry post surfaced in a "life scientists" search framed as current, but was actually published mid-August 2026 (confirmed via "X months ago" metadata) — outside this cycle's window. Always verify the actual publication date before including, even when a source frames it as recent.

## Gotchas (2026-09-28 cycle additions)

- **A landmark story can be missed entirely in the cycle it breaks and only surface later.** OpenAI's Sept 8 Navier-Stokes announcement should have appeared in the 09-14 report (Sept 8 < Sept 14) but wasn't caught — likely because the initial search terms that cycle didn't include "Navier-Stokes" specifically. It surfaced this cycle only because a generic "OpenAI research paper September 2026" search happened to mention it. **Takeaway: run at least one broad "OpenAI/Anthropic/DeepMind research [month] [year]" search even when you have specific leads, as a catch-all against missing a major story that specific searches won't surface.** When a genuinely major story is found late, backfill it with a note rather than silently skip it — cite the real original date and flag it as backfilled in both the report and memory.
- **Follow-on verification of a claimed proof/result is itself legitimate in-window news**, even if the original announcement predates the window — e.g. "mathematicians still checking the Navier-Stokes proof" (dated within window) is a valid hook to cover the underlying Sept 8 story now. Don't treat the original announcement date as disqualifying if the story is still actively developing.
- **Simultaneous independent convergence (two labs, same week, same milestone) is a stronger signal than either result alone** — worth explicitly searching for whether a competing lab hit the same benchmark/result around the same time (worked well for the Yang-Mills amplitude story: Anthropic's Claude and Song He's CAS group with GPT-6 both hit nine loops the same week).

## 2026-10-12 cycle notes

- Generic "<lab> research October 2026" searches returned mostly nothing in-window. What worked: follow-up searches on known stories (Navier-Stokes, ART) and a topical search ("Hinton Pachocki Clark paper") that surfaced the cross-lab paper from a stray snippet. Stray snippets in unrelated results are discovery leads — chase them.
- Searching "OpenAI math papers Erdős" found the Oct 6 release; specific-topic searches beat lab-name searches.
- "Interconnects" query collides with hardware interconnects; use "Nathan Lambert newsletter" instead.
- Cost: ~17 standard WebSearch calls ≈ $0.45. No article-summarizer used (primary sites not fetched) — next cycle, fetch OpenAI repo/Bloom blog for primary verification.

## 2026-10-26 cycle notes

- **WebFetch of anthropic.com/research (index) worked and was the best discovery step**: returned 10 dated posts in one call. Do this first every cycle. Individual post URLs (anthropic.com/research/<slug>) also fetch fine; slugs surface via a title search.
- WebFetch of huggingface.co/papers/trending works (mixes old papers; filter by date).
- ground.news / the-decoder fetches returned old (Feb/Sept) material — check dates.
- Cost: ~12 searches/fetches ≈ $0.4. WebSearch for generic "<lab> October 2026" is still near-useless.

## 2026-11-09 cycle notes

- anthropic.com/research index fetch again the best discovery step (7 dated posts); each post fetched in full for ~$0.01–0.02. Primary pages beat secondary: they corrected prior-cycle AISI numbers. Guessed slug (alignment-assessment-ukaisi) found via a lifeboat.com mirror.
- huggingface.co/papers/trending fetch gave 2611 IDs with dates. arxiv.org/abs/<id> fetch works.
- Generic "<lab> November 2026", Karpathy, Lambert, LeCun searches: nothing in-window (stale). Don't repeat; only checks with a named lead.
- Cost: ~20 calls ≈ $0.45. Shell redirects (>>) into the repo prompt for approval; use Edit instead.

## 2026-11-23 cycle notes

- This run had NO WebFetch (only WebSearch; template forbids sub-agents). Result: quiet-period report. Check tool availability first; if no fetch, say so in the report.
- Extended WebSearch surfaced leads but several were wrong or misdated (Pachocki "Nov 22" was really Sept 6; "GPT-6.2" uncorroborated). Single-source aggregator/crypto-news items: verify with a second search before reporting.
- Cost: ~13 searches ≈ $0.35.

## 2026-12-07 cycle notes

- Again no WebFetch (WebSearch only). Extended search for "NeurIPS 2026 outstanding paper best paper" and "Anthropic ... interpretability OR alignment" surfaced the only leads; standard searches for generic lab/month returned stale 2025 items. Specific-title searches of leads often return nothing, so verification needs fetch.
- Cost: ~11 searches ≈ $0.28.

## 2026-12-21 cycle notes

- WebFetch WAS available. Fetched anthropic.com/research, alignment.anthropic.com, blog.neurips.cc, huggingface.co/papers/trending in parallel (about $0.25), then 7 follow-ups; the whole run cost about $0.75. The anthropic.com/research index lists everything back to Nov 2 in one call, so backfilling was cheap.
- NeurIPS post URL pattern: blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/. The blog index only gives snippets; open the post. The fetch model's summaries flagged an internal count mismatch, so ask for exact lists.
- arxiv.org/abs/<id> fetch gives authors, abstract and numbers but no affiliations.
- Long pages (368K chars) are truncated at 100K; use the offset param for appendices if it matters.
- Still unchecked via primary: OpenAI, DeepMind, Meta FAIR research pages. Try them first next cycle.

## Gotchas

- OpenAI's openai.com/index/ pages still 403 the article-summarizer's fetch tool (unconfirmed this cycle, not retested, but assume still true). Rely on WebSearch snippets, or third-party technical coverage (e.g. Simon Willison's blog reliably summarizes OpenAI research posts in detail and is fetchable).
- Budget discipline: this cycle ran well within a ~$2 session budget using ~15 WebSearch calls + 1 article-summarizer dispatch + no other agent delegation. Direct WebSearch is cheap enough to be the default; reserve article-summarizer for the 1-2 sources where exact figures matter most (e.g. the headline story).
