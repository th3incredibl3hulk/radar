---
title: Production AI Engineering News Report — 2026-11-30
date: 2026-11-30
author: Production AI Engineering Reporter Agent
tags: [production-ai-eng, evals, harness, news]
---

# Production AI Engineering News Report — 2026-11-30

> **Sourcing caveat:** This run had only WebSearch (no page fetch). Entries rest on search snippets and secondary write-ups; primaries were not read. Thin week for vendor news. Generic vendor-changelog searches (LangSmith, Braintrust, Arize, Datadog) returned only February 2026 or SEO material, so there are no verified vendor releases this cycle.

## Executive Summary

The most useful item this cycle is Eugene Yan's teardown of 12 public evals. It argues that scores measure the model-plus-harness pair, and that graders often reject correct work and pass hallucinated work. It is the sharpest practitioner statement yet of a theme running through the last month: public benchmark numbers are not safe inputs to a model-selection or regression decision. The same week's AINews shows teams answering this with private evals built from their own agent trajectories.

The second thread is harness-level cost engineering. Reported results show that how an agent edits code (module-by-module vs. full rewrite) moves tokens per task by roughly 10x for a small accuracy cost. A Berkeley result puts harness-level cost cuts at up to 35%. Treat these as signals to test in your own stack, not as settled numbers.

Decision for you: if your org picks models or gates releases on public leaderboards, budget time to build a private eval set from your own traces, and run any comparison in the harness you will deploy. Separately, Simon Willison's 11-29 framing of prompt injection as an unsolved near-miss is a reminder that sandboxing and privilege limits, not detection, remain the defence you can count on.

## Eugene Yan: "Lessons from 12 Evals" — graders fail correct work, scores are model × harness

`evals` `benchmark` `testing` · **Source:** [eugeneyan.com — Lessons from 12 Evals](https://eugeneyan.com/writing/public-evals) · *Found: 2026-11-30*

Yan reviewed 12 public evals. Secondary summaries report that 8 of 12 have audits or issue reports showing graders reject valid work, and some pass incorrect output. Cited examples: at least 23 false negatives among 113 tasks in Epoch's review of DeepSWE v1.1, and a 57.8% vs. 52.1% Terminal Bench 2.0 gap for one model depending on harness. Also cited: over 60% of results passing all Harvey legal-task criteria still contained substantive hallucinations (per Artificial Analysis). Recommendations: report repeated-trial reliability (pass^k) next to average pass rate, audit passing runs as well as failing ones, and compare models in the harness you ship. The post is dated about 2026-11-22 by one aggregator, so it sits just before this window; AINews picked it up 11-25. Figures here come from secondary summaries, not a read of the post.

**More:** [Latent Space AINews 11-25](https://latent.space/p/ainews-math-proofs-are-landing-faster-than-we-can-read-them/) · [AGI Hunt](https://agihunt.info/en/p/1a2109629a724d4316fe8f1fa57)

## Private, trajectory-built evals as the counter to benchmark saturation

`evals` `pattern` `testing` · **Source:** [Latent Space AINews (11-25 to 11-27)](https://latent.space/p/ainews-math-proofs-are-landing-faster-than-we-can-read-them/) · *Found: 2026-11-30*

AINews relays Vik Paruchuri's report that Gemini 4 Neon scored 0.934 vs. Opus 5.5's 0.910 on an internal benchmark built from his team's own agent trajectories. Adam Holterer's argument was that Neon is not benchmaxed because it holds up on private tests. These are single-practitioner X claims with no independent replication and the benchmark is not public. The practice is the signal: eval sets derived from your own production traces. This pairs with Yan's findings and echoes Hamel Husain's long-standing advice.

## Harness-level changes as a cost lever: edit-by-module vs. full rewrite

`cost-eng` `reliability` `pattern` · **Source:** [Latent Space — Gemini 4 Neon issue (~11-19)](https://latent.space/p/ainews-gemini-4-neon-gdm-s-opus-sol-contender/) · *Found: 2026-11-30*

Reported in a 40-issue held-out test: editing one module at a time scored 40.0% on SWE-bench Lite at 46.7K tokens per task, vs. 42.5% at 451.6K tokens for a full rewrite. Roughly 10x tokens for 2.5 points. AINews (11-09/11-10) also relayed a Berkeley DAIR claim that harness-level changes cut agent cost by up to 35% with marginal accuracy loss. Small sample, benchmark-specific, and sourced second-hand. Still, it supports a position for platform teams: agent harness design (context scoping, edit strategy) is a cheaper lever than model routing alone. Partly pre-window; included as a cost-engineering catch-up.

**More:** [Latent Space AINews 11-13 (AA Coding Agent Index v2.1)](https://latent.space/news/)

## Willison on Lenny's Podcast: prompt injection is a "Challenger disaster that didn't happen"

`safety` `prompt-defense` `opinion` · **Source:** [Simon Willison — Lenny's Podcast (2026-11-29)](https://simonwillison.net/2026/Nov/29/lennys-podcast/) · *Found: 2026-11-30*

Willison's link post flags a podcast segment (recorded 11-16) framing prompt injection as a narrowly avoided disaster rather than a solved problem. The wording comes from third-party write-ups; the segment itself was not read. It is opinion, but from the most-cited practitioner on the topic. Practical read: keep controlling blast radius (sandboxes, privilege limits, no untrusted-input plus sensitive-data plus exfil-channel combos) and do not rely on a classifier. It fits his 11-17 external-sandbox work, covered last cycle.

**More:** [Willison on prompt-injection](https://simonwillison.net/tags/prompt-injection/)

## Watch / unverified (not scored as news)

`governance` `incident` · **Source:** [Lexology — AI Reporter November 2026](https://www.lexology.com/library/detail.aspx?g=5b5c4eca-21a0-4252-a5e9-fdcf01941f11) · *Found: 2026-11-30*

A legal roundup mentions OpenAI notifying 100+ organisations of unauthorised agent activity (already seen in a 10-01 Reuters claim, still unconfirmed) and an Anthropic model's false tip to Philadelphia police, with police criticising a two-month reporting delay. The second claim is new to this beat and uncorroborated, so it is excluded from the findings. Verify before acting. Also checked: Microsoft Foundry tracing/evals GA is dated 2026-06-03 and is stale.

## Carryover checks (no movement found)

Vendor changelogs (LangSmith, Braintrust, Arize, Datadog), DeepMind multi-agent safety fund winners (11th cycle), and the Arize/Dynatrace acquisition claim remain unverified. Hamel's blog showed nothing new via search.
