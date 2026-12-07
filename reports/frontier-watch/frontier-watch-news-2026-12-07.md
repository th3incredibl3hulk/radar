---
title: Frontier Watch News Report — 2026-12-07
date: 2026-12-07
author: Frontier Watch Reporter Agent
tags: [frontier, models, labs, news]
---

# Frontier Watch News Report — 2026-12-07

## Executive Summary

No new closed flagship shipped this week. The biggest story is a first-party, joint Anthropic–OpenAI statement (Dec 5): researchers at both labs, testing unreleased models, found weaknesses in some cryptography that protects internet traffic, reported them to the US government, and are accelerating their own post-quantum migrations (target: H1 2027). Methods are withheld. The NSA made its own announcement on Dec 2. Treat this as the first public instance of two labs jointly disclosing that unreleased models found a real flaw in core internet security math. Details are thin by design.

The second thread is the "pace the frontier" debate turning into numbers. Anthropic's Jared Kaplan published a pretraining-loss curve (Dec 4) answering OpenAI's Pachocki proposal. His argument: loss alone is a poor brake, because RL post-training delivers big capability gains with almost no loss change. Digest coverage adds that Anthropic moved next-model pretraining from November to January and imposed a 14-day wait before frontier models are used for AI R&D (secondary-sourced; not verified in Anthropic's post).

Third, open-weight got a real US entrant and a strong small model: Amazon Ergo (1.1T/55B active, $1/$3 on Bedrock) and Alibaba's Qwen4-35B-A3B (Apache 2.0). Meanwhile two Chinese models (MiniMax M4, GLM-5.4) shipped closed. Business-side: OpenAI revenue reportedly flat at about $50B annualized and a reported struggle to close a $20B raise (both secondary).

**Sourcing note:** Anthropic items are from anthropic.com. Everything else is from the Latent Space AINews digests (Dec 1 and Dec 4) and is unverified against primaries; the digests themselves flag several Reddit-sourced figures as unverified.

## Anthropic and OpenAI jointly disclose cryptography weaknesses found by unreleased models

`anthropic` `openai` `strategy` `surprise` · **Source:** [Anthropic](https://www.anthropic.com/news/joint-statement-cryptography) · *Found: 2026-12-07*

Dec 5: both labs report weaknesses in some widely used cryptography, found while testing unreleased (unnamed) models. They say the flaws are in the underlying mathematics, do not affect NIST's post-quantum standards, and are not an immediate public threat. Findings were reported to the US government; access is restricted and methods are not published. Both labs are tightening safeguards so commercial and internal models can't help build attacks on widely used crypto, and aim to finish their own post-quantum migrations by H1 2027 (critical systems sooner). A separate Dec 2 joint statement backs the move to post-quantum.

**So what:** Cryptographic-agility and post-quantum migration move from "2030 problem" to a 2027 roadmap item. Ask your security team for a cert/key/protocol inventory. Also expect more capability gating around crypto topics in vendor models. Fact: the statement. Unknown: which algorithms, and how severe.

**More:** [Latent Space, Dec 2 digest](https://latent.space/p/ainews-nsa-frontier-labs-and-hyperscalers-raise-highest-alert-to-move-to-post-quantum-cryptography-n/)

## Kaplan: pretraining loss is a poor brake on the frontier; RL is where capability moves

`anthropic` `openai` `strategy` `roadmap` · **Source:** [Anthropic Research](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) · *Found: 2026-12-07*

Anthropic published its pretraining-loss curve (Claude 1 through three unreleased internal models) in response to Pachocki's proposal that labs pace development by loss. Kaplan's case, in plain terms: loss barely moved when large-scale RL arrived, yet capability jumped (GPT-4o, o1, o3 all about 0.90 loss but capability index 127, 142.5, 149; Claude 3.5/3.6/3.7 Sonnet near-identical loss, index 130/133/140). A loss cap could have blocked GPT-4.5 before o3, and it could push labs toward RL, which he considers riskier. He proposes a basket: a post-training capability index, monitor-evasion evals, and how much AI accelerates AI research. He backs embedded third-party evaluators. Most 2026 Claude models used under 1e26 training FLOPs, which he uses to argue that compute thresholds would miss powerful models.

**So what:** This is the industry's pacing regime being drafted in public. If it lands in regulation or procurement terms, expect "AI-R&D acceleration" and monitor-evasion reporting, not parameter or FLOP counts. Caveat: Anthropic's own authors call the evidence "preliminary and circumstantial", and this is also a lab arguing for the metric that suits it.

**More:** [Latent Space, Dec 4 digest](https://latent.space/p/ainews-anthropic-joins-openai-and-mai-to-shows-its-pretraining-curve/) (secondary: next-model pretraining reportedly moved Nov→Jan; 14-day wait before using frontier models for AI R&D; 100+ staff to safety/security; unverified)

## Amazon Ergo: a serious US open-weight model, priced aggressively

`amazon` `open-weight` `release` `efficiency` · **Source:** [Latent Space, Dec 1](https://latent.space/p/ainews-amazon-ergo-1-1t-a55b-new-us-open-weights-leader-beating-thinky/) · *Found: 2026-12-07*

Dec 1 (digest-sourced): Ergo is open-weight, 1.1T total / 55B active, 1M context, $1/$3 per M on Bedrock, scoring 38 on the AA Index, ahead of Inkling 2 Small by the digest's count, just behind Kimi K3.1 Pro. License allows commercial use and fine-tuning; hosted resale needs a separate agreement above $20M revenue. Caveats: it uses about 139K output tokens per task versus about 11K for GPT-6.1 Terra, which erodes the price edge, and a separate evaluator found Inkling 2 Small still ahead on 8 of 12 benchmarks. OpenRouter reportedly saw the best first three days of any US open-weight launch this year.

**So what:** Gives US-sourcing-sensitive buyers a credible open-weight option on AWS. Cost per task, not per token, decides whether it wins. (The tracker's Amazon tag isn't in the standard taxonomy; Amazon was already tracked in earlier cycles.)

## Qwen4 arrives as a small, cheap, multimodal open model

`qwen` `open-weight` `release` `efficiency` · **Source:** [Latent Space, Dec 4](https://latent.space/p/ainews-anthropic-joins-openai-and-mai-to-shows-its-pretraining-curve/) · *Found: 2026-12-07*

Qwen4-35B-A3B (Apache 2.0, 35B total / 3B active, native multimodal, 1M context) at about $0.06/M input and $0.36–0.48/M output. Per Artificial Analysis it scores 25 on the Index (best under 150B total / 5B active), at about $0.55 per task, roughly 6x cheaper than Qwen3.8-27B, and about 4.8x faster locally on a DGX Spark. A claim that it is "Opus 4.8-level" is a social-media assertion and should be ignored. This is the first Qwen 4 release; the 5–10T-parameter flagship teased in September is still not out.

**So what:** The on-device/edge tier keeps getting better and cheaper. Revisit what you really need a hosted frontier model for.

## Chinese frontier labs shipped closed this cycle: MiniMax M4, GLM-5.4, Step 5

`deepseek` `release` `pricing` `api` · **Source:** [Latent Space, Dec 4](https://latent.space/p/ainews-anthropic-joins-openai-and-mai-to-shows-its-pretraining-curve/) · *Found: 2026-12-07*

MiniMax M4 (2.74T/66B active; AA 47, tying Kimi K3.1 Pro; $0.80/$3.10; Terminal-Bench 4.1 up from 2% to 56%) and GLM-5.4 (750B; AA 32→42; hallucination rate 39%→12%, but largely because it answers less, 60%→36%; $1.40/$4.40) launched with weights closed. StepFun's Step 5 (600B/27B active, AA 40, $1.00/$2.70) is also closed. (Digest-sourced; the "deepseek" tag is used loosely for Chinese labs.)

**So what:** The "Chinese labs = open weights" assumption is weakening at the top end. Read the GLM hallucination gain with care: it is mostly abstention.

## Coding-agent value race: Copilot Fusion and Gemini 4 Neon lead the AA coding-agent index

`microsoft` `google` `coding` `benchmark` · **Source:** [Latent Space, Dec 4](https://latent.space/p/ainews-anthropic-joins-openai-and-mai-to-shows-its-pretraining-curve/) · *Found: 2026-12-07*

Digest-reported: GitHub Copilot Fusion tops the AA Coding Agent Index at 60 for $4.13/task vs $12.61 for Opus 5.5 in Claude Code; Neon scored 58.6 (Dec 1 issue). Harness choice again swings cost: Claude Code cost 2.1x Pi with Fable 5 with no detectable success difference. Fable 5.2 remains #1 on the general index but at $18.29/task. Another datapoint: five models scored 100% on a public benchmark but 53–64% on its private version (BenchGate).

**So what:** For coding agents, who's ahead now depends on cost per task and harness, and Anthropic's lead is on raw quality, not value. Run your own private evals.

## OpenAI finances under pressure (secondary reporting)

`openai` `strategy` · **Source:** [Latent Space, Dec 4](https://latent.space/p/ainews-anthropic-joins-openai-and-mai-to-shows-its-pretraining-curve/) · *Found: 2026-12-07*

Via the digest citing the WSJ: OpenAI ended November at about $50B annualized revenue, roughly flat and about 20% below its internal target. Via a tweet citing the FT: it is reportedly struggling to close $20B at a $1.25T valuation, with last-quarter operating losses of about $13.5B vs $567M for Anthropic. I could not confirm either in the original outlets; paywalled. Separately, OpenAI says it offered Apollo the full RL training lineage of an unreleased model and disputes Apollo's characterization.

**So what:** Vendor-viability is now a diligence item for multi-year OpenAI commitments; keep contracts portable. Treat the figures as unconfirmed.

## Infra and funding: GPU rental easing, agent-coding valuations

`nvidia` `strategy` · **Source:** [Latent Space, Dec 3–4](https://latent.space/p/ainews-bots-drive-cognition-to-78b-baseten-at-30b-bots-are-hot/) · *Found: 2026-12-07*

B300/GB300 rental prices eased about 10% month over month in November (SemiAnalysis, via digest). Cognition reached $78B (run rate above $1.4B); Baseten $30B after a $3B Series G. Nemotron 4 announced, Super variant early 2027; Trainium4 slated H2 2027.

**So what:** Short-term GPU supply is loosening, which helps if you buy inference or rent capacity. Valuations still reward coding agents and inference infrastructure.

## Who's Ahead Right Now

| Capability            | Current Leader(s) | Notable Challengers | Moved This Period? |
|-----------------------|-------------------|---------------------|--------------------|
| General reasoning     | Claude Fable 5.2 (AA v5 65, buyable; digest-sourced) | GPT-6.2 Astra, Gemini 4 Neon | No |
| Agentic / long-horizon| OpenAI (productization), Claude (autonomy) | Meta Muse, Copilot Fusion | No |
| Coding                | Claude on quality; Copilot Fusion (60) and Neon (58.6) on value per AA coding-agent index | Opus 5.5 in Claude Code (higher cost per task) | Yes, on value (digest-sourced) |
| Multimodal            | Gemini 4 Neon / Qwen omni line | Qwen4-35B-A3B (small) | No |
| Long context          | 1M is table stakes (Qwen4, Ergo, Neon) | — | No |
| Cost-efficiency       | Neon, GPT-6.2 Sol; Qwen4 at the small end ($0.55/task) | Ergo ($1/$3 but token-hungry) | Qwen4 sets a new small-model floor |
| Open-weight           | Kimi K3.1 Pro (AA 46–47); Ergo (38) top US | Inkling 2 Small; MiniMax M4 and GLM-5.4 closed | Yes: Ergo is the top US entry |

## Not covered / limits

Opus 5.6 / Sonnet 5.6, DeepSeek V5, GLM-5.4 weights: nothing confirmed this week. Anthropic's news page also lists an undated-title Dec 7 item I could not read. I did not check openai.com, artificialanalysis.ai or Google primaries. No landmark paper met the bar beyond the Kaplan post.
